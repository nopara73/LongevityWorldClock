/* Innovations factorization and forward/adjoint solve for an integrated
   Matern 3/2 slope. State = cumulative loss, scaled slope, derivative.
   Observations at the same site have independent noise variance 1/count. */
#include <math.h>
#ifdef _WIN32
#define PUBLIC __declspec(dllexport)
#else
#define PUBLIC
#endif
PUBLIC double factor(int n, double *z, double *c, double b, double r,
                     double *R) {
  double S = 0, P[3][3] = {{0}},
         V = (b == 0 ? 0
                     : (isinf(b)
                            ? r
                            : r / (2 * (3 / b + (1 / b + 3) * expm1(-1 / b)))));
  P[1][1] = P[2][2] = V;
  for (int i = 0; i < n; i++) {
    double h = i ? z[i] - z[i - 1] : z[i], u = b == 0 ? 0 : h / b, e = exp(-u);
    double a = 2 - (2 + u) * e, d = 1 - (1 + u) * e;
    if (isinf(b)) {
      a = h;
      d = 0;
    }
    double A[3][3] = {
        {1, a, d}, {0, (1 + u) * e, u * e}, {0, -u * e, (1 - u) * e}};
    double T[3][3] = {{0}};
    for (int j = 0; j < 3; j++)
      for (int k = 0; k < 3; k++)
        for (int l = 0; l < 3; l++)
          T[j][k] += A[j][l] * P[l][k];
    for (int j = 0; j < 3; j++)
      for (int k = 0; k <= j; k++) {
        double q =
            j == 0
                ? (b == 0 ? r * h
                          : (isinf(b) ? r * h * h
                                      : V * 2 * (3 * u + (u + 3) * expm1(-u))))
                : (k == 0 ? (j == 1 ? a : -d) * V : (j == k ? V : 0));
        q -= V * (A[j][1] * A[k][1] + A[j][2] * A[k][2]);
        for (int l = 0; l < 3; l++)
          q += T[j][l] * A[k][l];
        P[j][k] = P[k][j] = q;
      }
    double f = 1 / c[i] + P[0][0];
    S += log(f);
    double *p = R + 10 * i;
    p[0] = a;
    p[1] = d;
    p[2] = A[1][1];
    p[3] = A[1][2];
    p[4] = A[2][2];
    p[5] = 1 / f;
    for (int j = 0; j < 3; j++)
      p[6 + j] = P[j][0] / f;
    for (int j = 0; j < 3; j++)
      for (int k = 0; k < 3; k++)
        P[j][k] -= p[6 + j] * p[6 + k] * f;
  }
  return S;
}
PUBLIC void solve(int n, int m, double *R, double *B, double *work) {
  for (int pass = 0; pass < 2; pass++) {
    double *x = work, *y = work + m, *z = work + 2 * m;
    for (int j = 0; j < 3 * m; j++)
      work[j] = 0;
    for (int i = 0; i < n; i++) {
      int k = (pass ? n - 1 - i : i);
      double *p = R + 10 * k, *b = B + m * k;
      for (int j = 0; j < m; j++) {
        double a = x[j], d = y[j], f = z[j];
        if (!pass) {
          double v = a + p[0] * d + p[1] * f, u = b[j] - v;
          x[j] = v + p[6] * u;
          y[j] = p[2] * d + p[3] * f + p[7] * u;
          z[j] = -p[3] * d + p[4] * f + p[8] * u;
          b[j] = u * p[5];
        } else {
          double v = b[j] + a * p[6] + d * p[7] + f * p[8];
          a -= v;
          x[j] = a;
          y[j] = p[0] * a + p[2] * d - p[3] * f;
          z[j] = p[1] * a + p[3] * d + p[4] * f;
          b[j] = v;
        }
      }
    }
  }
}
