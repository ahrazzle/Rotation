#!/usr/bin/env python3
"""A0-BOUNDARY SPARC pilot: reproducible galaxy-blocked interpolation comparison.

Input: official SPARC Rotmod_LTG.zip (175 *_rotmod.dat files).
Dependencies: numpy, pandas, scipy.
This is a transparent pilot, not a full nuisance-profiled AQUAL/QUMOND solver.
"""
from __future__ import annotations
import argparse, hashlib, io, json, math, pathlib, urllib.request, zipfile
import numpy as np
import pandas as pd
from scipy.optimize import least_squares, brentq
from sklearn.model_selection import KFold

URL = "https://zenodo.org/records/16284118/files/Rotmod_LTG.zip?download=1"
A0_CANON = 1.2e-10
G_KPC_KMS2_MSUN = 4.300917270e-6
KPC_M = 3.085677581491367e19
KM_S_M = 1e3

def load_zip(path: pathlib.Path):
    raw = path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    zf = zipfile.ZipFile(io.BytesIO(raw))
    frames = []
    for name in zf.namelist():
        if not name.lower().endswith("_rotmod.dat"):
            continue
        # SPARC rotmod columns: R, Vobs, errV, Vgas, Vdisk, Vbul, SBdisk, SBbul.
        arr = np.loadtxt(zf.open(name), comments="#")
        if arr.ndim == 1: arr = arr[None, :]
        if arr.shape[1] < 6: continue
        d = pd.DataFrame(arr[:, :8] if arr.shape[1] >= 8 else arr[:, :6],
                         columns=["R","Vobs","errV","Vgas","Vdisk","Vbul"] +
                         (["SBdisk","SBbul"] if arr.shape[1] >= 8 else []))
        d["galaxy"] = pathlib.PurePosixPath(name).name.replace("_rotmod.dat","")
        frames.append(d)
    if not frames: raise RuntimeError("No *_rotmod.dat files found in archive")
    return pd.concat(frames, ignore_index=True), sha

def mu_simple(y): return y/(1+y)
def mu_standard(y): return y/np.sqrt(1+y*y)
def mu_zf(y,n): return y/(1+y**n)**(1/n)

def mond_accel(gN, a0, family, n=2.0):
    x = np.maximum(gN/a0, 1e-30)
    if family == "simple":
        y = 0.5*(x + np.sqrt(x*x + 4*x))
    elif family == "standard":
        z = 0.5*(x*x + np.sqrt(x**4 + 4*x*x))
        y = np.sqrt(z)
    elif family == "zf":
        flat=x.ravel(); vals=[]
        for q in flat:
            vals.append(brentq(lambda yy: mu_zf(yy,n)*yy-q, 1e-12, max(1e4, q*1e4)))
        y=np.asarray(vals).reshape(x.shape)
    else: raise ValueError(family)
    return a0*y

def prepare(df, ups):
    d=df.copy()
    d=d[(d.R>0)&(d.Vobs>0)&(d.errV>0)].copy()
    # Baryonic circular-speed-squared; gas term is signed in source but enters mass
    # contribution as Vgas*abs(Vgas); stellar terms scale with M/L.
    vbar2=d.Vgas*np.abs(d.Vgas) + ups*d.Vdisk**2 + 0.7*d.Vbul**2
    d=d[vbar2>0].copy(); vbar2=vbar2.loc[d.index]
    d["gN"]=vbar2/(d.R*KPC_M)*1e6
    d["gobs"]=d.Vobs**2/(d.R*KPC_M)*1e6
    d["sig_logg"]=np.maximum((2*d.errV/d.Vobs)/np.log(10),0.015)
    return d.replace([np.inf,-np.inf],np.nan).dropna(subset=["gN","gobs","sig_logg"])

def fit(df, family, fit_n=False):
    lgN=np.log10(df.gN.to_numpy()); lgO=np.log10(df.gobs.to_numpy())
    sig=df.sig_logg.to_numpy()
    def residual(p):
        a0=10**p[0]; n=p[1] if fit_n else 2.0
        pred=mond_accel(10**lgN,a0,family,n)
        return (np.log10(pred)-lgO)/sig
    p0=[np.log10(A0_CANON),2.0] if fit_n else [np.log10(A0_CANON)]
    lo=[-12,0.25] if fit_n else [-12]
    hi=[-8,4.0] if fit_n else [-8]
    res=least_squares(residual,p0,bounds=(lo,hi),max_nfev=2000)
    return {"a0_m_s2":10**res.x[0],"n":float(res.x[1]) if fit_n else None,
            "chi2":float(np.sum(res.fun**2)),"dof":int(len(res.fun)-len(res.x)),
            "reduced_chi2":float(np.sum(res.fun**2)/max(1,len(res.fun)-len(res.x))),
            "n_points":int(len(res.fun))}

def score(df, family, pars):
    pred=mond_accel(df.gN.to_numpy(),pars["a0_m_s2"],family,pars.get("n") or 2.0)
    r=(np.log10(pred)-np.log10(df.gobs.to_numpy()))/df.sig_logg.to_numpy()
    return {"n":len(r),"chi2":float(r@r),"mean_abs_log10_resid":float(np.mean(np.abs(np.log10(pred)-np.log10(df.gobs.to_numpy()))))}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--zip",default="Rotmod_LTG.zip")
    ap.add_argument("--ups-disk",type=float,default=0.5)
    ap.add_argument("--folds",type=int,default=5)
    ap.add_argument("--seed",type=int,default=20261226)
    ap.add_argument("--download",action="store_true")
    ap.add_argument("--out",default="a0_boundary_results.json")
    args=ap.parse_args()
    zp=pathlib.Path(args.zip)
    if args.download and not zp.exists():
        urllib.request.urlretrieve(URL,zp)
    if not zp.exists(): raise SystemExit(f"Missing {zp}; download official SPARC archive or use --download")
    raw,sha=load_zip(zp); d=prepare(raw,args.ups_disk)
    groups=np.array(sorted(d.galaxy.unique()))
    kf=KFold(n_splits=args.folds,shuffle=True,random_state=args.seed)
    results={"dataset":"SPARC Rotmod_LTG.zip","source_url":URL,"sha256":sha,
      "n_galaxies":int(len(groups)),"n_points":int(len(d)),"ups_disk":args.ups_disk,
      "ups_bulge":0.7,"folds":args.folds,"seed":args.seed,"models":{}}
    for fam in ["baryons_only","simple","standard","zf"]:
        fold=[]
        for tr,te in kf.split(groups):
            train=d[d.galaxy.isin(groups[tr])]
            test=d[d.galaxy.isin(groups[te])]
            if fam=="baryons_only":
                pred=test.gN.to_numpy()
                rr=(np.log10(pred)-np.log10(test.gobs.to_numpy()))/test.sig_logg.to_numpy()
                fold.append({"n":len(rr),"chi2":float(rr@rr)})
            else:
                pars=fit(train,fam,fit_n=(fam=="zf"))
                fold.append(score(test,fam,pars))
        if fam=="baryons_only":
            results["models"][fam]={"heldout_folds":fold}
        else:
            results["models"][fam]={"global_fit":fit(d,fam,fit_n=(fam=="zf")),
                                    "heldout_folds":fold,
                                    "heldout_chi2":sum(x["chi2"] for x in fold),
                                    "heldout_n":sum(x["n"] for x in fold)}
    pathlib.Path(args.out).write_text(json.dumps(results,indent=2))
    print(json.dumps(results,indent=2))
if __name__=="__main__": main()
