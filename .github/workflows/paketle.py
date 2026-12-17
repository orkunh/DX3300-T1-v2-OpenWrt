#!/usr/bin/env python3
"""Kullanım: paketle.py OEM.bin rootfs.squashfs cikti.bin [--farkli-kernel]
Başlık ve kernel, cihazınıza ait OEM imajından alınır. Cihaza hiçbir şey yazmaz."""
import hashlib, struct, sys, zlib

MATRIX_KERNEL = "756817fac995ab51c05b424c734f9e539af92ef8ff0630ac4769086e57f1e38f"
HDR, HCRC = 372, 0x170

def crc(data):
    return zlib.crc32(data) ^ 0xFFFFFFFF

def check(ok, msg):
    if not ok:
        sys.exit("HATA: " + msg)

def header_crc(h):
    return crc(h[:HCRC] + bytes(4))   # 372 baytlık başlık, bu alan sıfırlanmış

def main(oem_path, root_path, out_path, other_kernel):
    oem = open(oem_path, "rb").read()
    root = open(root_path, "rb").read()
    check(oem[:4] == b"2RDH" and struct.unpack_from(">I", oem, 4)[0] == HDR, "başlık 2RDH/372 değil")
    total, body = struct.unpack_from(">II", oem, 8)
    check(total == len(oem), "OEM uzunluk alanı tutmuyor")
    check(body == crc(oem[HDR:]), "OEM gövde CRC tutmuyor")
    check(struct.unpack_from(">I", oem, HCRC)[0] == header_crc(oem[:HDR]), "OEM başlık CRC tutmuyor")
    klen, rmax = struct.unpack_from(">II", oem, 80)
    kernel = oem[HDR:HDR + klen]
    check(oem[HDR + klen:HDR + klen + 4] == b"hsqs", "OEM rootfs beklenen yerde değil")
    ksha = hashlib.sha256(kernel).hexdigest()
    print("OEM kernel SHA-256:", ksha)
    check(ksha == MATRIX_KERNEL or other_kernel,
          "kernel Matrix kerneliyle aynı değil; modül uyumunu doğrulamadan devam etmeyin")
    check(root[:4] == b"hsqs" and struct.unpack_from("<H", root, 20)[0] == 2, "rootfs LZMA SquashFS değil")
    check(len(root) <= rmax, "rootfs bölüm sınırını aşıyor")
    h = bytearray(oem[:HDR])
    struct.pack_into(">II", h, 8, HDR + klen + len(root), crc(kernel + root))
    struct.pack_into(">I", h, HCRC, header_crc(bytes(h)))
    open(out_path, "xb").write(bytes(h) + kernel + root)
    print("Yazıldı:", out_path, HDR + klen + len(root), "bayt")

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--farkli-kernel"]
    check(len(a) == 3, __doc__)
    main(*a, "--farkli-kernel" in sys.argv)
