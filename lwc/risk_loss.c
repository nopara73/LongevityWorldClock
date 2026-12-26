/* Optional CPU implementation of the same weighted conditional loss as
   lwc.fit.conditional_loss. Every pair contributes. Interpolate the softplus
   and derivative at the nearest 1/32 with a sixth-order Taylor polynomial.
   On |delta| <= 1/64 the logistic derivative error is below 1e-12.
   Outside the grid use the stable exact elementary expressions. */
#include <math.h>
#include <stdint.h>
#ifdef _WIN32
#define LWC_PUBLIC __declspec(dllexport)
#else
#define LWC_PUBLIC
#endif

LWC_PUBLIC double paired_loss(int64_t n, const int32_t *a, const int32_t *b,
                              const double *mass, const double *z,
                              const double *table, double *v) {
    double sum = 0;
    int64_t i = 0;
    while (i < n) {
        int u = a[i];
        double za = z[u], left = 0, total = 0;
        do {
            int j = b[i];
            double x = z[j] - za;
            double p, f;
            if (fabs(x) <= 16) {
                int k = (int)(x*32 + 512.5);
                const double *q = table + 7*k;
                double h = x - (k-512) * (1./32);
                f = q[0]+h*(q[1]+h*(q[2]+h*(q[3]+h*(q[4]+h*(q[5]+h*q[6])))));
                p = q[1]+h*(2*q[2]+h*(3*q[3]+h*(4*q[4]+h*(5*q[5]+h*6*q[6]))));
            } else {
                double r = exp(-fabs(x));
                f = fmax(x,0) + log1p(r);
                p = (x > 0 ? 1. : r) / (1.+r);
            }
            double s = mass[i] * p;
            left += s;
            v[j] += s;
            total += mass[i] * f;
            ++i;
        } while (i < n && a[i] == u);
        sum += total;
        v[u] -= left;
    }
    return sum;
}
