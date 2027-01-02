#include <stdint.h>
#ifdef _WIN32
__declspec(dllexport)
#endif
double exact_mass(int64_t n,const int32_t* i,const int32_t* j,const double* w,const double* x){
    double a0=0.,a1=0.,a2=0.,a3=0.;
    int64_t t=0;
    for (;t+3<n;t+=4){
        #define COR(k) (w[t+k]*(0.5*(x[i[t+k]]>x[j[t+k]])+0.5*(x[i[t+k]]>=x[j[t+k]])))
        a0+=COR(0);a1+=COR(1);a2+=COR(2);a3+=COR(3);
    }
    for(;t<n;t++) a0+=COR(0);
    return a0+a1+a2+a3;
}

/* Exact concordance for the constraint. The compact kernel estimates a
   gradient for proposing steps only. Scores already use the usual rounding. */
#ifdef _WIN32
__declspec(dllexport)
#endif
double mass_gradient(int64_t n, const int32_t* i, const int32_t* j,
                     const double* w, const double* z, double h, double* g) {
    const double inv = 1.0 / h;
    double mass = 0.0;
    for (int64_t t = 0; t < n; ++t) {
        const int a = i[t], b = j[t];
        const double d = z[a] - z[b];
        mass += w[t] * ((d > 0) + 0.5 * (d == 0));
        if (d < h && d > -h) {
            const double v = d * inv;
            const double f = 0.75 * w[t] * (1.0 - v * v) * inv;
            g[a] += f;
            g[b] -= f;
        }
    }
    return mass;
}
