project('7zip', ['c', 'cpp'],
  version: '26.6.0',
  meson_version: '>=0.60.0',
  default_options: [
    'c_std=c11',
    'cpp_std=c++11',
    'buildtype=release',
    'warning_level=2',
  ],
)

# =====================================================================
# 平台与工具链
# =====================================================================
cc  = meson.get_compiler('c')
cpp = meson.get_compiler('cpp')
host = host_machine

is_windows  = host.system() == 'windows'
is_linux    = host.system() == 'linux'
is_darwin   = host.system() == 'darwin'
is_bsd      = ['freebsd', 'openbsd', 'netbsd', 'dragonfly'].contains(host.system())
is_posix    = not is_windows

is_msvc     = cc.get_id() == 'msvc'
is_clangcl  = cc.get_id() == 'clang-cl'
is_msvc_like = is_msvc or is_clangcl
is_mingw    = is_windows and cc.get_id() == 'gcc'

cpu     = host.cpu_family()
is_x86  = cpu == 'x86'
is_x64  = cpu == 'x86_64'
is_arm  = cpu == 'arm'
is_arm64 = cpu == 'aarch64'
is_x86_any = is_x86 or is_x64

use_asm_opt      = get_option('use_asm')
st_mode          = get_option('st_mode')
enable_rar       = get_option('rar')
enable_rar_compress = get_option('rar_compress')
external_codecs  = get_option('external_codecs')
macos_output_so  = get_option('macos_output_so')

# =====================================================================
# 宏定义
# =====================================================================
z7_defs = []
if external_codecs
  z7_defs += '-DZ7_EXTERNAL_CODECS'
endif
if st_mode
  z7_defs += '-DZ7_ST'
endif
if not enable_rar
  z7_defs += ['-DDISABLE_RAR', '-DDISABLE_RAR_COMPRESS']
elif not enable_rar_compress
  z7_defs += '-DDISABLE_RAR_COMPRESS'
endif

# =====================================================================
# 包含目录（相对根目录）
# =====================================================================
inc_dirs = include_directories(
  'C',
  'CPP/Common',
  'CPP/Windows',
  'CPP/Windows/Control',
  'CPP/7zip/Common',
  'CPP/7zip/Archive',
  'CPP/7zip/Archive/Common',
  'CPP/7zip/Archive/7z',
  'CPP/7zip/Archive/Cab',
  'CPP/7zip/Archive/Chm',
  'CPP/7zip/Archive/Iso',
  'CPP/7zip/Archive/Nsis',
  'CPP/7zip/Archive/Rar',
  'CPP/7zip/Archive/Tar',
  'CPP/7zip/Archive/Udf',
  'CPP/7zip/Archive/Wim',
  'CPP/7zip/Archive/Zip',
  'CPP/7zip/Compress',
  'CPP/7zip/Crypto',
  'CPP/7zip/Bundles/Format7zF',
)

# =====================================================================
# 源文件分组
# =====================================================================

# COMMON_OBJS（Arc.mak ∪ Arc_gcc.mak，含 Sha1Prepare/Sha256Prepare）
sources_common = files(
  'CPP/Common/CRC.cpp',
  'CPP/Common/CrcReg.cpp',
  'CPP/Common/DynLimBuf.cpp',
  'CPP/Common/IntToString.cpp',
  'CPP/Common/LzFindPrepare.cpp',
  'CPP/Common/Md5Reg.cpp',
  'CPP/Common/MyMap.cpp',
  'CPP/Common/MyString.cpp',
  'CPP/Common/MyVector.cpp',
  'CPP/Common/MyXml.cpp',
  'CPP/Common/NewHandler.cpp',
  'CPP/Common/Sha1Prepare.cpp',
  'CPP/Common/Sha1Reg.cpp',
  'CPP/Common/Sha256Prepare.cpp',
  'CPP/Common/Sha256Reg.cpp',
  'CPP/Common/Sha3Reg.cpp',
  'CPP/Common/Sha512Prepare.cpp',
  'CPP/Common/Sha512Reg.cpp',
  'CPP/Common/StringConvert.cpp',
  'CPP/Common/StringToInt.cpp',
  'CPP/Common/UTFConvert.cpp',
  'CPP/Common/Wildcard.cpp',
  'CPP/Common/Xxh64Reg.cpp',
  'CPP/Common/XzCrc64Init.cpp',
  'CPP/Common/XzCrc64Reg.cpp',
)

# WIN_OBJS（非 MT 部分）
sources_win = files(
  'CPP/Windows/FileDir.cpp',
  'CPP/Windows/FileFind.cpp',
  'CPP/Windows/FileIO.cpp',
  'CPP/Windows/FileName.cpp',
  'CPP/Windows/PropVariant.cpp',
  'CPP/Windows/PropVariantConv.cpp',
  'CPP/Windows/PropVariantUtils.cpp',
  'CPP/Windows/System.cpp',
  'CPP/Windows/TimeUtils.cpp',
)

# 7ZIP_COMMON_OBJS（非 MT）
sources_7zip_common = files(
  'CPP/7zip/Common/CreateCoder.cpp',
  'CPP/7zip/Common/CWrappers.cpp',
  'CPP/7zip/Common/InBuffer.cpp',
  'CPP/7zip/Common/InOutTempBuffer.cpp',
  'CPP/7zip/Common/FilterCoder.cpp',
  'CPP/7zip/Common/LimitedStreams.cpp',
  'CPP/7zip/Common/LockedStream.cpp',
  'CPP/7zip/Common/MethodId.cpp',
  'CPP/7zip/Common/MethodProps.cpp',
  'CPP/7zip/Common/OffsetStream.cpp',
  'CPP/7zip/Common/OutBuffer.cpp',
  'CPP/7zip/Common/ProgressUtils.cpp',
  'CPP/7zip/Common/PropId.cpp',
  'CPP/7zip/Common/StreamObjects.cpp',
  'CPP/7zip/Common/StreamUtils.cpp',
  'CPP/7zip/Common/UniqBlocks.cpp',
)

# MT 相关（非 ST_MODE 时包含）
sources_mt = files(
  'CPP/Windows/Synchronization.cpp',
  'CPP/7zip/Common/MemBlocks.cpp',
  'CPP/7zip/Common/OutMemStream.cpp',
  'CPP/7zip/Common/ProgressMt.cpp',
  'CPP/7zip/Common/StreamBinder.cpp',
  'CPP/7zip/Common/VirtThread.cpp',
)
sources_mt_c = files(
  'C/LzFindMt.c',
  'C/Threads.c',
)

# AR_OBJS
sources_ar = files(
  'CPP/7zip/Archive/ApfsHandler.cpp',
  'CPP/7zip/Archive/ApmHandler.cpp',
  'CPP/7zip/Archive/ArHandler.cpp',
  'CPP/7zip/Archive/ArjHandler.cpp',
  'CPP/7zip/Archive/Base64Handler.cpp',
  'CPP/7zip/Archive/Bz2Handler.cpp',
  'CPP/7zip/Archive/ComHandler.cpp',
  'CPP/7zip/Archive/CpioHandler.cpp',
  'CPP/7zip/Archive/CramfsHandler.cpp',
  'CPP/7zip/Archive/DeflateProps.cpp',
  'CPP/7zip/Archive/DmgHandler.cpp',
  'CPP/7zip/Archive/ElfHandler.cpp',
  'CPP/7zip/Archive/ExtHandler.cpp',
  'CPP/7zip/Archive/FatHandler.cpp',
  'CPP/7zip/Archive/FlvHandler.cpp',
  'CPP/7zip/Archive/GzHandler.cpp',
  'CPP/7zip/Archive/GptHandler.cpp',
  'CPP/7zip/Archive/HandlerCont.cpp',
  'CPP/7zip/Archive/HfsHandler.cpp',
  'CPP/7zip/Archive/IhexHandler.cpp',
  'CPP/7zip/Archive/LpHandler.cpp',
  'CPP/7zip/Archive/LzhHandler.cpp',
  'CPP/7zip/Archive/LzmaHandler.cpp',
  'CPP/7zip/Archive/MachoHandler.cpp',
  'CPP/7zip/Archive/MbrHandler.cpp',
  'CPP/7zip/Archive/MslzHandler.cpp',
  'CPP/7zip/Archive/MubHandler.cpp',
  'CPP/7zip/Archive/NtfsHandler.cpp',
  'CPP/7zip/Archive/PeHandler.cpp',
  'CPP/7zip/Archive/PpmdHandler.cpp',
  'CPP/7zip/Archive/QcowHandler.cpp',
  'CPP/7zip/Archive/RpmHandler.cpp',
  'CPP/7zip/Archive/SparseHandler.cpp',
  'CPP/7zip/Archive/SplitHandler.cpp',
  'CPP/7zip/Archive/SquashfsHandler.cpp',
  'CPP/7zip/Archive/SwfHandler.cpp',
  'CPP/7zip/Archive/UefiHandler.cpp',
  'CPP/7zip/Archive/VdiHandler.cpp',
  'CPP/7zip/Archive/VhdHandler.cpp',
  'CPP/7zip/Archive/VhdxHandler.cpp',
  'CPP/7zip/Archive/VmdkHandler.cpp',
  'CPP/7zip/Archive/XarHandler.cpp',
  'CPP/7zip/Archive/XzHandler.cpp',
  'CPP/7zip/Archive/ZHandler.cpp',
  'CPP/7zip/Archive/ZstdHandler.cpp',
)

# AR_COMMON_OBJS
sources_ar_common = files(
  'CPP/7zip/Archive/Common/CoderMixer2.cpp',
  'CPP/7zip/Archive/Common/DummyOutStream.cpp',
  'CPP/7zip/Archive/Common/FindSignature.cpp',
  'CPP/7zip/Archive/Common/InStreamWithCRC.cpp',
  'CPP/7zip/Archive/Common/ItemNameUtils.cpp',
  'CPP/7zip/Archive/Common/MultiStream.cpp',
  'CPP/7zip/Archive/Common/OutStreamWithCRC.cpp',
  'CPP/7zip/Archive/Common/OutStreamWithSha1.cpp',
  'CPP/7zip/Archive/Common/HandlerOut.cpp',
  'CPP/7zip/Archive/Common/ParseProperties.cpp',
)

# 7Z_OBJS
sources_7z = files(
  'CPP/7zip/Archive/7z/7zCompressionMode.cpp',
  'CPP/7zip/Archive/7z/7zDecode.cpp',
  'CPP/7zip/Archive/7z/7zEncode.cpp',
  'CPP/7zip/Archive/7z/7zExtract.cpp',
  'CPP/7zip/Archive/7z/7zFolderInStream.cpp',
  'CPP/7zip/Archive/7z/7zHandler.cpp',
  'CPP/7zip/Archive/7z/7zHandlerOut.cpp',
  'CPP/7zip/Archive/7z/7zHeader.cpp',
  'CPP/7zip/Archive/7z/7zIn.cpp',
  'CPP/7zip/Archive/7z/7zOut.cpp',
  'CPP/7zip/Archive/7z/7zProperties.cpp',
  'CPP/7zip/Archive/7z/7zSpecStream.cpp',
  'CPP/7zip/Archive/7z/7zUpdate.cpp',
  'CPP/7zip/Archive/7z/7zRegister.cpp',
)

# CAB_OBJS
sources_cab = files(
  'CPP/7zip/Archive/Cab/CabBlockInStream.cpp',
  'CPP/7zip/Archive/Cab/CabHandler.cpp',
  'CPP/7zip/Archive/Cab/CabHeader.cpp',
  'CPP/7zip/Archive/Cab/CabIn.cpp',
  'CPP/7zip/Archive/Cab/CabRegister.cpp',
)

# CHM_OBJS
sources_chm = files(
  'CPP/7zip/Archive/Chm/ChmHandler.cpp',
  'CPP/7zip/Archive/Chm/ChmIn.cpp',
)

# ISO_OBJS
sources_iso = files(
  'CPP/7zip/Archive/Iso/IsoHandler.cpp',
  'CPP/7zip/Archive/Iso/IsoHeader.cpp',
  'CPP/7zip/Archive/Iso/IsoIn.cpp',
  'CPP/7zip/Archive/Iso/IsoRegister.cpp',
)

# NSIS_OBJS
sources_nsis = files(
  'CPP/7zip/Archive/Nsis/NsisDecode.cpp',
  'CPP/7zip/Archive/Nsis/NsisHandler.cpp',
  'CPP/7zip/Archive/Nsis/NsisIn.cpp',
  'CPP/7zip/Archive/Nsis/NsisRegister.cpp',
)

# TAR_OBJS
sources_tar = files(
  'CPP/7zip/Archive/Tar/TarHandler.cpp',
  'CPP/7zip/Archive/Tar/TarHandlerOut.cpp',
  'CPP/7zip/Archive/Tar/TarHeader.cpp',
  'CPP/7zip/Archive/Tar/TarIn.cpp',
  'CPP/7zip/Archive/Tar/TarOut.cpp',
  'CPP/7zip/Archive/Tar/TarUpdate.cpp',
  'CPP/7zip/Archive/Tar/TarRegister.cpp',
)

# UDF_OBJS
sources_udf = files(
  'CPP/7zip/Archive/Udf/UdfHandler.cpp',
  'CPP/7zip/Archive/Udf/UdfIn.cpp',
)

# WIM_OBJS
sources_wim = files(
  'CPP/7zip/Archive/Wim/WimHandler.cpp',
  'CPP/7zip/Archive/Wim/WimHandlerOut.cpp',
  'CPP/7zip/Archive/Wim/WimIn.cpp',
  'CPP/7zip/Archive/Wim/WimRegister.cpp',
)

# ZIP_OBJS
sources_zip = files(
  'CPP/7zip/Archive/Zip/ZipAddCommon.cpp',
  'CPP/7zip/Archive/Zip/ZipHandler.cpp',
  'CPP/7zip/Archive/Zip/ZipHandlerOut.cpp',
  'CPP/7zip/Archive/Zip/ZipIn.cpp',
  'CPP/7zip/Archive/Zip/ZipItem.cpp',
  'CPP/7zip/Archive/Zip/ZipOut.cpp',
  'CPP/7zip/Archive/Zip/ZipUpdate.cpp',
  'CPP/7zip/Archive/Zip/ZipRegister.cpp',
)

# COMPRESS_OBJS（不含 RAR 解码器）
sources_compress = files(
  'CPP/7zip/Compress/Bcj2Coder.cpp',
  'CPP/7zip/Compress/Bcj2Register.cpp',
  'CPP/7zip/Compress/BcjCoder.cpp',
  'CPP/7zip/Compress/BcjRegister.cpp',
  'CPP/7zip/Compress/BitlDecoder.cpp',
  'CPP/7zip/Compress/BranchMisc.cpp',
  'CPP/7zip/Compress/BranchRegister.cpp',
  'CPP/7zip/Compress/ByteSwap.cpp',
  'CPP/7zip/Compress/BZip2Crc.cpp',
  'CPP/7zip/Compress/BZip2Decoder.cpp',
  'CPP/7zip/Compress/BZip2Encoder.cpp',
  'CPP/7zip/Compress/BZip2Register.cpp',
  'CPP/7zip/Compress/CopyCoder.cpp',
  'CPP/7zip/Compress/CopyRegister.cpp',
  'CPP/7zip/Compress/Deflate64Register.cpp',
  'CPP/7zip/Compress/DeflateDecoder.cpp',
  'CPP/7zip/Compress/DeflateEncoder.cpp',
  'CPP/7zip/Compress/DeflateRegister.cpp',
  'CPP/7zip/Compress/DeltaFilter.cpp',
  'CPP/7zip/Compress/ImplodeDecoder.cpp',
  'CPP/7zip/Compress/LzfseDecoder.cpp',
  'CPP/7zip/Compress/LzhDecoder.cpp',
  'CPP/7zip/Compress/Lzma2Decoder.cpp',
  'CPP/7zip/Compress/Lzma2Encoder.cpp',
  'CPP/7zip/Compress/Lzma2Register.cpp',
  'CPP/7zip/Compress/LzmaDecoder.cpp',
  'CPP/7zip/Compress/LzmaEncoder.cpp',
  'CPP/7zip/Compress/LzmaRegister.cpp',
  'CPP/7zip/Compress/LzmsDecoder.cpp',
  'CPP/7zip/Compress/LzOutWindow.cpp',
  'CPP/7zip/Compress/LzxDecoder.cpp',
  'CPP/7zip/Compress/PpmdDecoder.cpp',
  'CPP/7zip/Compress/PpmdEncoder.cpp',
  'CPP/7zip/Compress/PpmdRegister.cpp',
  'CPP/7zip/Compress/PpmdZip.cpp',
  'CPP/7zip/Compress/QuantumDecoder.cpp',
  'CPP/7zip/Compress/ShrinkDecoder.cpp',
  'CPP/7zip/Compress/XpressDecoder.cpp',
  'CPP/7zip/Compress/XzDecoder.cpp',
  'CPP/7zip/Compress/XzEncoder.cpp',
  'CPP/7zip/Compress/ZDecoder.cpp',
  'CPP/7zip/Compress/ZlibDecoder.cpp',
  'CPP/7zip/Compress/ZlibEncoder.cpp',
  'CPP/7zip/Compress/ZstdDecoder.cpp',
)

# CRYPTO_OBJS（不含 RAR 加密）
sources_crypto = files(
  'CPP/7zip/Crypto/7zAes.cpp',
  'CPP/7zip/Crypto/7zAesRegister.cpp',
  'CPP/7zip/Crypto/HmacSha1.cpp',
  'CPP/7zip/Crypto/HmacSha256.cpp',
  'CPP/7zip/Crypto/MyAes.cpp',
  'CPP/7zip/Crypto/MyAesReg.cpp',
  'CPP/7zip/Crypto/Pbkdf2HmacSha1.cpp',
  'CPP/7zip/Crypto/RandGen.cpp',
  'CPP/7zip/Crypto/WzAes.cpp',
  'CPP/7zip/Crypto/ZipCrypto.cpp',
  'CPP/7zip/Crypto/ZipStrong.cpp',
)

# C_OBJS（必编 C 源）
sources_c_common = files(
  'C/7zBuf2.c',
  'C/7zStream.c',
  'C/Alloc.c',
  'C/Bcj2.c',
  'C/Bcj2Enc.c',
  'C/Blake2s.c',
  'C/Bra.c',
  'C/Bra86.c',
  'C/BraIA64.c',
  'C/BwtSort.c',
  'C/CpuArch.c',
  'C/Delta.c',
  'C/HuffEnc.c',
  'C/LzFind.c',
  'C/Lzma2Dec.c',
  'C/Lzma2DecMt.c',
  'C/Lzma2Enc.c',
  'C/LzmaDec.c',
  'C/LzmaEnc.c',
  'C/Md5.c',
  'C/MtCoder.c',
  'C/MtDec.c',
  'C/Ppmd7.c',
  'C/Ppmd7Dec.c',
  'C/Ppmd7aDec.c',
  'C/Ppmd7Enc.c',
  'C/Ppmd8.c',
  'C/Ppmd8Dec.c',
  'C/Ppmd8Enc.c',
  'C/Sha3.c',
  'C/Sha512.c',
  'C/Sha512Opt.c',
  'C/SwapBytes.c',
  'C/Xxh64.c',
  'C/Xz.c',
  'C/XzDec.c',
  'C/XzEnc.c',
  'C/XzIn.c',
  'C/ZstdDec.c',
  'C/Aes.c',
  'C/7zCrc.c',
  'C/XzCrc64.c',
  'C/Sha1.c',
  'C/Sha256.c',
)

# 目标追加（Format7zF 特有）
sources_target = files(
  'CPP/7zip/Compress/CodecExports.cpp',
  'CPP/7zip/Archive/ArchiveExports.cpp',
  'CPP/7zip/Archive/DllExports2.cpp',
)

# =====================================================================
# ASM 探测
# =====================================================================
# ASM support policy:
#   - MSVC Windows: ml / ml64 (x86/x64), armasm / armasm64 (ARM/ARM64)
#   - ARM64 (MSVC): LzmaDecOpt.S via clang-cl
#   - ARM64 (POSIX/MinGW clang): LzmaDecOpt.S via cc
#   - x86/x64 non-MSVC (Linux, macOS, BSD, MinGW): asmc only
#     (asmc-linux is accepted as an alias; uasm / jwasm are NOT supported)

asm_kind = 'none'
asm_tool = disabler()

if not use_asm_opt.disabled()
  if is_msvc_like
    if is_x64
      t = find_program('ml64', required: false)
      if t.found()
        asm_tool = t
        asm_kind = 'ml64'
      endif
    elif is_x86
      t = find_program('ml', required: false)
      if t.found()
        asm_tool = t
        asm_kind = 'ml'
      endif
    elif is_arm64
      t = find_program('armasm64', required: false)
      if t.found()
        asm_tool = t
        asm_kind = 'armasm64'
      endif
    elif is_arm
      t = find_program('armasm', required: false)
      if t.found()
        asm_tool = t
        asm_kind = 'armasm'
      endif
    endif
  elif is_x86_any
    # 非 MSVC：asmc（或 asmc-linux 别名）唯一支持。uasm / jwasm 不再探测。
    t = find_program('asmc', 'asmc-linux', required: false)
    if t.found()
      asm_tool = t
      asm_kind = 'asmc'
    endif
  endif
endif

if asm_kind != 'none'
  message('Assembler: ' + asm_kind + ' (' + asm_tool.full_path() + ')')
endif

# =====================================================================
# ASM 编译标志
# =====================================================================
aflags = []
if asm_kind in ['ml64', 'ml']
  aflags = ['/nologo', '/c']
elif asm_kind in ['asmc']
  aflags = ['-nologo', '-c']
  if is_posix
    aflags += '-fPIC'
  endif
  if is_x64
    if is_mingw
      aflags += '-win64'
    else
      aflags += ['-elf64', '-DABI_LINUX']
    endif
  elif is_x86
    if is_mingw
      aflags += ['-coff', '-DABI_CDECL']
    else
      aflags += ['-elf', '-DABI_LINUX', '-DABI_CDECL']
    endif
  endif
endif

if is_msvc_like
  obj_ext = 'obj'
else
  obj_ext = 'o'
endif

# =====================================================================
# ASM/C Opt 对象选择
# =====================================================================
asm_objs       = []
c_opt_sources  = []
c_extra_args   = []   # 全局 C 宏（用于 Z7_LZMA_DEC_OPT）

asm_x86_ok = is_x86_any and (asm_kind in ['ml64', 'ml', 'asmc'])
asm_x64_only = is_x64 and (asm_kind in ['ml64', 'asmc'])

# CrcOpt
if asm_x86_ok
  asm_objs += custom_target('asm_7zCrcOpt',
    input: 'Asm/x86/7zCrcOpt.asm',
    output: '7zCrcOpt.' + obj_ext,
    command: [asm_tool, aflags, '-Fo@OUTPUT@', '@INPUT@'])
else
  c_opt_sources += files('C/7zCrcOpt.c')
endif

# XzCrc64Opt
if asm_x86_ok
  asm_objs += custom_target('asm_XzCrc64Opt',
    input: 'Asm/x86/XzCrc64Opt.asm',
    output: 'XzCrc64Opt.' + obj_ext,
    command: [asm_tool, aflags, '-Fo@OUTPUT@', '@INPUT@'])
else
  c_opt_sources += files('C/XzCrc64Opt.c')
endif

# Sha1Opt / Sha256Opt
if asm_x86_ok
  asm_objs += custom_target('asm_Sha1Opt',
    input: 'Asm/x86/Sha1Opt.asm',
    output: 'Sha1Opt.' + obj_ext,
    command: [asm_tool, aflags, '-Fo@OUTPUT@', '@INPUT@'])
  asm_objs += custom_target('asm_Sha256Opt',
    input: 'Asm/x86/Sha256Opt.asm',
    output: 'Sha256Opt.' + obj_ext,
    command: [asm_tool, aflags, '-Fo@OUTPUT@', '@INPUT@'])
else
  c_opt_sources += files('C/Sha1Opt.c', 'C/Sha256Opt.c')
endif

# Sort
if asm_x86_ok
  asm_objs += custom_target('asm_Sort',
    input: 'Asm/x86/Sort.asm',
    output: 'Sort.' + obj_ext,
    command: [asm_tool, aflags, '-Fo@OUTPUT@', '@INPUT@'])
else
  c_opt_sources += files('C/Sort.c')
endif

# AesOpt
if asm_x86_ok
  asm_objs += custom_target('asm_AesOpt',
    input: 'Asm/x86/AesOpt.asm',
    output: 'AesOpt.' + obj_ext,
    command: [asm_tool, aflags, '-Fo@OUTPUT@', '@INPUT@'])
else
  c_opt_sources += files('C/AesOpt.c')
endif

# LzFindOpt（非 ST）
use_lzfind_opt = not st_mode
if use_lzfind_opt
  if asm_x64_only
    asm_objs += custom_target('asm_LzFindOpt',
      input: 'Asm/x86/LzFindOpt.asm',
      output: 'LzFindOpt.' + obj_ext,
      command: [asm_tool, aflags, '-Fo@OUTPUT@', '@INPUT@'])
  else
    c_opt_sources += files('C/LzFindOpt.c')
  endif
endif

# LzmaDecOpt（x64 ASM / ARM64 .S）
use_lzma_dec_asm = false
if asm_kind in ['ml64', 'asmc'] and is_x64
  asm_objs += custom_target('asm_LzmaDecOpt',
    input: 'Asm/x86/LzmaDecOpt.asm',
    output: 'LzmaDecOpt.' + obj_ext,
    command: [asm_tool, aflags, '-Fo@OUTPUT@', '@INPUT@'])
  use_lzma_dec_asm = true
elif is_arm64 and not use_asm_opt.disabled()
  if is_msvc_like
    # Windows ARM64 需要 clang-cl
    if is_msvc
      clangcl = find_program('clang-cl', required: false)
      if clangcl.found()
        asm_objs += custom_target('asm_LzmaDecOpt_arm64',
          input: 'Asm/arm64/LzmaDecOpt.S',
          output: 'LzmaDecOpt_arm64.' + obj_ext,
          command: [clangcl, '--target=arm64-pc-windows-msvc',
                    '-c', '-I', meson.current_source_dir() / 'Asm/arm64',
                    '@INPUT@', '-o', '@OUTPUT@'],
          depend_files: 'Asm/arm64/7zAsm.S')
        use_lzma_dec_asm = true
      endif
    else
      # clang-cl 或 MinGW clang
      asm_objs += custom_target('asm_LzmaDecOpt_arm64',
        input: 'Asm/arm64/LzmaDecOpt.S',
        output: 'LzmaDecOpt_arm64.' + obj_ext,
        command: [cc, '-c',
                  '-I', meson.current_source_dir() / 'Asm/arm64',
                  '@INPUT@', '-o', '@OUTPUT@'],
        depend_files: 'Asm/arm64/7zAsm.S')
      use_lzma_dec_asm = true
    endif
  else
    # 非 Windows ARM64：cc 直接编译 .S
    c_opt_sources += files('Asm/arm64/LzmaDecOpt.S')
    use_lzma_dec_asm = true
  endif
endif

if use_lzma_dec_asm
  c_extra_args += '-DZ7_LZMA_DEC_OPT'
endif

# =====================================================================
# 条件源文件
# =====================================================================
# MT（非 ST_MODE）：LzFindMt + Threads 与 MT C++ 一同处理
if not st_mode
  sources_mt_all = sources_mt + sources_mt_c
elif is_mingw
  # MinGW ST 模式保留 Threads.c
  sources_mt_all = files('C/Threads.c')
else
  sources_mt_all = []
endif

# RAR handler
sources_rar = []
if enable_rar
  sources_rar += files(
    'CPP/7zip/Archive/Rar/RarHandler.cpp',
    'CPP/7zip/Archive/Rar/Rar5Handler.cpp',
  )
  sources_rar += files(
    'CPP/7zip/Crypto/Rar20Crypto.cpp',
    'CPP/7zip/Crypto/Rar5Aes.cpp',
    'CPP/7zip/Crypto/RarAes.cpp',
  )
endif

# RAR compress
sources_rar_compress = []
if enable_rar_compress
  sources_rar_compress += files(
    'CPP/7zip/Compress/Rar1Decoder.cpp',
    'CPP/7zip/Compress/Rar2Decoder.cpp',
    'CPP/7zip/Compress/Rar3Decoder.cpp',
    'CPP/7zip/Compress/Rar3Vm.cpp',
    'CPP/7zip/Compress/Rar5Decoder.cpp',
    'CPP/7zip/Compress/RarCodecsRegister.cpp',
  )
endif

# =====================================================================
# 系统对象：资源 / MyWindows
# =====================================================================
sources_sys = []
extra_link_args = []
link_deps = []

if is_windows
  win = import('windows')
  sources_sys += win.compile_resources(
    'CPP/7zip/Bundles/Format7zF/resource.rc',
    include_directories: include_directories(
      'CPP/7zip/Bundles/Format7zF',
      'CPP/7zip',
      'C',
    ),
  )
  if is_msvc_like
    extra_link_args += ['user32.lib', 'advapi32.lib', 'shell32.lib',
                        'oleaut32.lib', 'ole32.lib']
  elif is_mingw
    extra_link_args += ['-luser32', '-ladvapi32', '-lshell32',
                        '-loleaut32', '-luuid', '-lole32',
                        '-lgdi32', '-lcomctl32', '-lcomdlg32']
  endif
else
  sources_sys += files('CPP/Common/MyWindows.cpp')
  link_deps += dependency('threads')
  if is_linux or is_bsd
    extra_link_args += '-ldl'
  endif
  if is_linux
    extra_link_args += '-Wl,-z,noexecstack'
  endif
endif

# =====================================================================
# 编译参数
# =====================================================================
c_args = z7_defs + c_extra_args
cpp_args = z7_defs

# 修复 glibc 下 -std=c11 隐藏 posix_memalign 的问题
c_args += ['-D_GNU_SOURCE']

if not is_msvc_like
  c_args += ['-Wall', '-Wextra']
  cpp_args += ['-Wall', '-Wextra']
endif
if get_option('werror')
  c_args += '-Werror'
  cpp_args += '-Werror'
endif

# =====================================================================
# 最终共享库
# =====================================================================
lib_suffix = 'so'
if is_windows
  lib_suffix = 'dll'
elif is_darwin and not macos_output_so
  lib_suffix = 'dylib'
endif

lib_kwargs = {
  'name_prefix': '',
  'name_suffix': lib_suffix,
  'include_directories': inc_dirs,
  'c_args': c_args,
  'cpp_args': cpp_args,
  'link_args': extra_link_args,
  'dependencies': link_deps,
  'install': true,
}
if is_windows
  lib_kwargs += {'vs_module_defs': 'CPP/7zip/Archive/Archive2.def'}
endif


all_sources = (
  sources_common + sources_win + sources_7zip_common +
  sources_ar + sources_ar_common + sources_7z + sources_cab +
  sources_chm + sources_iso + sources_nsis + sources_tar +
  sources_udf + sources_wim + sources_zip +
  sources_compress + sources_crypto +
  sources_c_common + sources_target +
  sources_mt_all + sources_rar + sources_rar_compress +
  c_opt_sources + asm_objs + sources_sys
)

shared_library('7z', all_sources, kwargs: lib_kwargs)
