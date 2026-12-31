"""take the grain out of a light picture (Open Image Denoise from Blender, on the graphics card)"""
import ctypes as C, os, numpy as np
B='D:/stick3d/blender53/blender.shared'; os.add_dll_directory(B); O=C.CDLL(B+'/OpenImageDenoise.dll'); V=C.c_void_p; S=C.c_size_t
for f,r,a in [('oidnNewDevice',V,[C.c_int]),('oidnCommitDevice',None,[V]),('oidnNewFilter',V,[V,C.c_char_p]),('oidnNewBuffer',V,[V,S]),('oidnReleaseBuffer',None,[V]),('oidnWriteBuffer',None,[V,S,S,V]),('oidnReadBuffer',None,[V,S,S,V]),('oidnSetFilterImage',None,[V,C.c_char_p,V,C.c_int,S,S,S,S,S]),('oidnSetFilterBool',None,[V,C.c_char_p,C.c_bool]),('oidnCommitFilter',None,[V]),('oidnExecuteFilter',None,[V]),('oidnGetDeviceError',C.c_int,[V,C.POINTER(C.c_char_p)]),('oidnReleaseFilter',None,[V]),('oidnReleaseDevice',None,[V])]: g=getattr(O,f); g.restype=r; g.argtypes=a
def halus(X):
    X=np.ascontiguousarray(X,'f4'); Y=np.zeros_like(X); h,w=X.shape[:2]; d=O.oidnNewDevice(0); O.oidnCommitDevice(d); b=[O.oidnNewBuffer(d,X.nbytes) for _ in 'ab']; O.oidnWriteBuffer(b[0],0,X.nbytes,X.ctypes.data); f=O.oidnNewFilter(d,b'RT'); O.oidnSetFilterBool(f,b'hdr',True)
    for n,q in ((b'color',b[0]),(b'output',b[1])): O.oidnSetFilterImage(f,n,q,3,w,h,0,0,0)
    O.oidnCommitFilter(f); O.oidnExecuteFilter(f); e=C.c_char_p(); k=O.oidnGetDeviceError(d,C.byref(e))
    if k: raise RuntimeError(e.value)
    O.oidnReadBuffer(b[1],0,Y.nbytes,Y.ctypes.data); O.oidnReleaseFilter(f); [O.oidnReleaseBuffer(q) for q in b]; O.oidnReleaseDevice(d); return Y
