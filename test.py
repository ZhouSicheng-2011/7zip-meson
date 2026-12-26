import ctypes as C

lib = C.CDLL('./build/7z.so')

# GetNumberOfFormats(UInt32 *numFormats)
n = C.c_uint32(0)
hr = lib.GetNumberOfFormats(C.byref(n))
print('GetNumberOfFormats hr=0x%08x numFormats=%d' % (hr & 0xffffffff, n.value))
assert hr == 0
assert n.value > 20, 'expected many formats'

# GetModuleProp(PROPID propID, PROPVARIANT *value)
# 先看 PROPID 定义：GetModuleProp 用的 propID 是 NArchive::NModulePropID
# 例如 kNumMethods = 6, kVersion = 1, kName = 0 等
class PROPVARIANT(C.Structure):
    _fields_ = [
        ('vt', C.c_ushort),
        ('r1', C.c_ushort),
        ('r2', C.c_ushort),
        ('r3', C.c_ushort),
        ('pad', C.c_uint64),
    ]

pv = PROPVARIANT()
hr = lib.GetModuleProp(0, C.byref(pv))  # 0 = kName? 需要按 PropID.h 确认
print('GetModuleProp(0) hr=0x%08x vt=%d' % (hr & 0xffffffff, pv.vt))
