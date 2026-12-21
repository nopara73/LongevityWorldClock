// Evaluate fitted polynomials directly. Tests compare both sides with lwc.score.
"use strict";

function onScale(t, value) {
  return ((t.log ? Math.log(value) : value) - t.center) / t.scale;
}
function rawValue(t, z) {
  const x = z * t.scale + t.center;
  return t.log ? Math.exp(x) : x;
}
function atZ(t, z) {
  const last = t.knots.length - 1;
  if (z < t.knots[0] || z > t.knots[last]) {
    const i = z < t.knots[0] ? 0 : last;
    const slope = t.outward[i === 0 ? 0 : 1];
    return t.heights[i] + slope * t.taper * Math.tanh(Math.abs(z - t.knots[i]) / t.taper);
  }
  let j = 0;
  while (j < last - 1 && z >= t.knots[j + 1]) j++;
  const dx = z - t.knots[j];
  const [a, b, c, d] = t.pieces[j];
  return ((a * dx + b) * dx + c) * dx + d;
}
function invalidReading(value, limits) {
  const [lo, inclusive, hi] = limits;
  if (!Number.isFinite(value)) return "Enter a number";
  if (lo !== null && (value < lo || (value === lo && !inclusive))) {
    if (lo < 0 && hi !== null) return "Use "+lo+" to "+hi;
    return (inclusive ? "Use at least " : "Use more than ")+lo;
  }
  if (hi !== null && value > hi) return "Check units · maximum "+hi;
  return null;
}
function evaluateTerm(t, readings, limits) {
  const [x, y] = t.fields.map(k => readings[k]);
  for (const key of t.fields) {
    const v = readings[key];
    if (v === null || v === undefined) return {error: "missing"};
    if (invalidReading(v, limits[key])) return {error: "invalid"};
  }
  let v;
  switch (t.op) {
    case "identity": v = x; break;
    case "ratio": v = x / y; break;
    case "acr": v = 100 * x / y; break;
    case "scaled": v = x / Math.sqrt(y); break;
    default: throw new Error("Unrecognized calculation");
  }
  if (!Number.isFinite(v) || (t.log && v <= 0)) return {error: "undefined"};
  const z = onScale(t, v);
  if (!Number.isFinite(z)) return {error: "undefined"};
  // Survey extrema describe evidence. The bounded curve in atZ extends past them.
  return {value: v, z, effect: atZ(t, z), outside: v < t.support[0] || v > t.support[1]};
}
// Identical to lwc.years.Scale. The age projection is separate from measurement support.
function referenceYears(scale, score) {
  if (!Number.isFinite(score)) throw new Error("A finite score is required");
  const {first_tick: first, ticks_per_score: resolution, years, slope} = scale;
  const last = years.length - 1, end = (first + last) / resolution;
  if (score >= end) return years[last] + (score - end) / slope;
  if (score <= first / resolution) return years[0];
  const u = score * resolution - first;
  const i = Math.min(Math.floor(u), last - 1);
  return years[i] + (u - i) * (years[i + 1] - years[i]);
}
function evaluate(model, readings) {
  if (Object.keys(readings).some(k => !Object.hasOwn(model.fields, k)))
    throw new Error("Unrecognized field");
  const terms = model.terms.map(t => evaluateTerm(t, readings, model.limits));
  const extrapolated = terms.flatMap((r,i) => r.outside ?
    [{metric:model.terms[i].metric,value:r.value,support:model.terms[i].support}] : []);
  const score = terms.some(r => r.error) ? null : terms.reduce((a,r) => a + r.effect, 0);
  if (score === null) return {terms, score, extrapolated, years:null, previousYears:null};
  const years = referenceYears(model.scale, score);
  // The historical calculator rejected profiles outside the training sample.
  if (extrapolated.length) return {terms, score, extrapolated, years, previousYears:null};
  // The two releases share input transforms, but have separate reference scales.
  const previousScore = terms.reduce((a,r,i) => a + atZ(model.terms[i].previous, r.z), 0);
  return {terms, score, extrapolated, years,
          previousYears:referenceYears(model.previous_scale, previousScore)};
}
