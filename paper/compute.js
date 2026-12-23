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
  const [x, y, z3] = t.fields.map(k => readings[k]);
  for (const key of t.fields) {
    const v = readings[key];
    if (v === null || v === undefined) return {error: "missing"};
    if (invalidReading(v, limits[key])) return {error: "invalid"};
  }
  let v;
  switch (t.op) {
    case "identity": v = x; break;
    case "troponin": v = Math.max(6, Math.floor(x + 0.5)); break;
    case "absi": {
      const metres = z3 / 100;
      const bmi = y / (metres * metres);
      v = (x / 100) / (bmi ** (2 / 3) * Math.sqrt(metres));
      break;
    }
    case "conicity": v = (x / 100) / (0.109 * Math.sqrt(100 * y / z3)); break;
    case "wwi": v = x / Math.sqrt(y); break;
    case "gnri": {
      const reference = z3 - 100 - (z3 - 150) / t.divisor;
      if (!(reference > 0)) return {error:"undefined",field:"height"};
      v = 14.89 * x + 41.7 * Math.min(1, y / reference);
      break;
    }
    case "bmi": v = x / (y / 100) ** 2; break;
    case "sum": v = x + y; break;
    case "ratio10": v = 10 * x / y; break;
    case "ratio100": v = 100 * x / y; break;
    case "difference": v = x - y; break;
    case "corrected_ca": v = x + 0.8 * (4 - y); break;
    case "ratio": v = x / y; break;
    case "acr": v = 100 * x / y; break;
    case "arm": v = x - Math.PI * y / 10; break;
    case "tyg": v = Math.log(x * y / 2); break;
    case "tyg_waist": v = x * Math.log(y * z3 / 2); break;
    case "lap": v = (x > t.offset ? x - t.offset : 1) * (0.01129 * y); break;
    default: throw new Error("Unrecognized calculation");
  }
  // A measured ESR can be zero. Evaluate the left tail at its limit.
  if (t.metric === 135 && t.log && v === 0)
    return {value: 0, z: -Infinity, effect: atZ(t, -Infinity), outside: true, limit: true};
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
function inconsistentVolumes(values) {
  const {fev1, fvc} = values;
  return Number.isFinite(fev1) && Number.isFinite(fvc) && fev1 > fvc && fvc > 0;
}
function conflicts(values) {
  const out = {};
  const {sbp, dbp, total_protein, albumin, wbc, lymphocytes, grip, other_grip} = values;
  if (inconsistentVolumes(values)) {
    out.fev1 = "FEV₁ cannot exceed FVC";
    out.fvc = "Check both volumes and their units";
  }
  if (dbp > 0 && sbp > 0 && dbp >= sbp)
    out.dbp = out.sbp = "Systolic pressure must exceed diastolic";
  if (albumin > 0 && total_protein > 0 && albumin >= total_protein)
    out.albumin = out.total_protein = "Total protein must exceed albumin";
  if (lymphocytes > wbc && wbc > 0)
    out.lymphocytes = out.wbc = "Lymphocytes cannot exceed total white cells";
  if (other_grip > grip && grip > 0)
    out.other_grip = out.grip = "Enter the stronger hand first";
  return out;
}
function evaluate(model, readings) {
  if (Object.keys(readings).some(k => !Object.hasOwn(model.fields, k)))
    throw new Error("Unrecognized field");
  const invalid = conflicts(readings);
  const terms = model.terms.map(t =>
    t.fields.some(k => invalid[k]) ? {error:"inconsistent"} : evaluateTerm(t, readings, model.limits));
  const extrapolated = terms.flatMap((r,i) => r.outside ?
    [{metric:model.terms[i].metric,value:r.value,support:model.terms[i].support}] : []);
  const score = Object.keys(invalid).length || terms.some(r => r.error) ? null : terms.reduce((a,r) => a + r.effect, 0);
  return {terms, score, extrapolated, years:score === null ? null : referenceYears(model.scale, score)};
}
