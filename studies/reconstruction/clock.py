"""One fit for the development database, personal profiles and age reference."""

import argparse
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import softmax

from lwc.production import records

from .alternatives import Mixture, fit_mixture, groups
from .components import COMPONENTS
from .database import materialize
from .unified import Transfer, _propose, _ranks, batches


def conditional_parts(model, mixture, known, z, ages):
    """Responsibilities for a research examination whose actual age is known."""
    parts = []
    likelihood = []
    for prior, mu, cov in zip(mixture.probability, mixture.center, mixture.covariance, strict=True):
        part = replace(model, trends=model.trends + mu, covariance=cov)
        parts.append(part)
        means, lower = part.latent([], known, None, ages)
        delta = np.linalg.solve(lower, (z - means).T)
        likelihood.append(np.log(prior) - np.log(lower.diagonal()).sum() - 0.5 * (delta**2).sum(0))
    return parts, softmax(np.stack(likelihood, axis=1), axis=1)


@dataclass
class Reconstruction:
    model: Transfer
    mixture: Mixture
    train: pd.DataFrame
    donors: pd.DataFrame
    sizes: dict

    @classmethod
    def fit(cls, p, v, keys, path, *, reuse=False):
        train = p[p.partition.eq("development")]
        donors = v.loc[train.index]
        model = Transfer.fit(train, donors, keys)
        _, _, sizes = _ranks(train, donors, model.columns)
        k = COMPONENTS[int(train.sex.iloc[0])]
        if reuse:
            with np.load(path) as f:
                mix = Mixture(f["probability"], f["center"], f["covariance"])
                if (
                    len(mix.probability) != k
                    or mix.center.shape != (k, len(model.columns))
                    or len(f["loglik"]) != 70
                ):
                    raise ValueError("Different mixture fit")
        else:
            mix, history = fit_mixture(model, train, donors, components=k)
            np.savez(
                path,
                probability=mix.probability,
                center=mix.center,
                covariance=mix.covariance,
                loglik=history,
            )
        return cls(model, mix, train, donors, sizes)

    def propose(self, model, w, s, known, targets, z, age, original, nodes):
        parts, prob = conditional_parts(model, self.mixture, known, z, age)
        # Allocate equal-mass nodes by midpoint integration of the component CDF.
        right = np.floor(prob.cumsum(axis=1) * nodes + 0.5).astype(int)
        right[:, -1] = nodes
        left = np.zeros(len(z), int)
        out = {k: np.full((len(z), nodes), np.nan) for k in targets}
        for part, end in zip(parts, right.T, strict=True):
            ix = np.flatnonzero(end > left)
            if len(ix):
                raw = {k: a[ix] for k, a in original.items()}
                draws = _propose(part, w, s, known, targets, z[ix], age[ix], raw, nodes)
                i, j = np.where(np.arange(nodes) < (end - left)[ix, None])
                for k in targets:
                    out[k][ix[i], left[ix[i]] + j] = draws[k][i, j]
            left = end
        return out

    def research(self, p, v, pairing):
        for part in ("development", "reference", "later", "audit"):
            ids = np.flatnonzero(p.partition.eq(part))
            if not len(ids):
                continue
            group, raw = p.iloc[ids], v.iloc[ids]
            print("research", part, len(ids), flush=True)
            # In the development set the transform is the training law itself.
            streams = (
                [(np.arange(len(group)), self.model, [])]
                if part == "development"
                else groups(self.model, group, raw, self.sizes, True, self.train, self.donors)
            )
            for pos, law, _ in streams:
                rows = ids[pos]

                class Pair:
                    def apply(self, index, data, targets, rows=rows):
                        return pairing.apply(rows[index], data, targets)

                for ix, draws, linked in batches(
                    law, p.iloc[rows], v.iloc[rows], law.keys, pairing=Pair(), propose=self.propose
                ):
                    yield rows[ix], draws, linked


def build(db, out, sex, fit=None):
    p, v, keys = records(db, sex)
    folder = out / f"private-{sex}"
    path = out / f"mixture-{sex}.npz"
    engine = Reconstruction.fit(p, v, keys, fit or path, reuse=fit is not None)
    if fit is not None:
        path.write_bytes(fit.read_bytes())
    summary, coverage = materialize(p, v, keys, folder, reconstruction=engine)
    summary.to_csv(out / f"people-{sex}.csv", index=False)
    coverage.to_csv(out / f"grid-{sex}.csv", index=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("db", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("sex", type=int)
    parser.add_argument("--fit", type=Path)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    build(args.db, args.out, args.sex, args.fit)
