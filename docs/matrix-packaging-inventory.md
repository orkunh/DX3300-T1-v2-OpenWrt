# Matrix V17 packaging tool inventory

## Static inspection of supplied source ZIP

Archive: Openwrt_Zyxel-EX3301-T0-main(1).zip. Tools were extracted and inspected using file/readelf, without executing them.

| Path | Bytes | SHA-256 |
|---|---:|---|
| repack_firmware_v17 | 6077408 | df3cfeb2fb6f12441ab8ca1ec8554bce59ff958aacf2be5aaf8763e97e8312b3 |
| tools/rebuild | 6074856 | ddd759fd8de1a989db286f6dead4df7796492e09cd99033749d41d7531cf4ede |
| tools/sign_ | 6069064 | 09fa445b166624398b93feb4a908ee2edccae421a18a139b29ceb17e8d7cb232 |

All three are stripped dynamically linked ELF64 little-endian x86-64 Linux executables. Interpreter: /lib64/ld-linux-x86-64.so.2. Declared shared-library dependencies: libdl.so.2, libz.so.1, libpthread.so.0, libc.so.6. Same ELF build ID: 3d4132e6aade8fe199dfd898058aa768ebd7f197. Different SHA-256 hashes; identical build IDs do not establish identical behavior.

Host architecture is compatible with the existing Ubuntu x86-64 runner, but runtime compatibility and behavior are not verified. The supplied archive and upstream tool listing do not provide corresponding packer source code or a documented standalone unsigned packaging interface. Do not infer the security properties of these binaries from their names.

## Hybrid build

The canonical hybrid workflow is .github/workflows/build-hybrid.yml. Successful run: https://github.com/orkunh/DX3300-T1-v2-OpenWrt/actions/runs/50050608035 . OEM kernel and LZMA rootfs were host-verified.

## Release gate

No packer was executed. No flashable BIN was generated. The published upstream guide describes repacking together with signature handling; the supported independent packing interface and legitimate update authentication procedure remain unverified. Request the developer's documented supported packaging interface and device compatibility guidance before integrating an opaque packer. Keep generated components and reports explicitly non-flashable until update format, authorization, device runtime and recovery criteria are satisfied.

DHCP/NAT activation and automatic reconnect remain unfinished. No additional duplicate rootfs build is necessary just for this inventory.

## December 17: latest audited R9 and vendor GPL build documentation

- Hybrid component build: https://github.com/orkunh/DX3300-T1-v2-OpenWrt/actions/runs/50130754457 (success).
- Independent integration audit: https://github.com/orkunh/DX3300-T1-v2-OpenWrt/actions/runs/50131259705 (success; OEM files protected, 31 additions, three changed original files).
- Offline component BIN: https://github.com/orkunh/DX3300-T1-v2-OpenWrt/actions/runs/50132417929/artifacts/17153415976 (25,369,916 bytes, SHA-256 ee97e929d38c89df09fdecf5e6fbd8c874c43dc02af298a28efb6e6f54fd9694). Not a firmware update; do not flash.
- Vendor GPL readiness review: https://github.com/orkunh/DX3300-T1-v2-OpenWrt/actions/runs/50133102203 (success). The ABVY 3.4 README documents DX3301-T0 family Linux compilation under Ubuntu 16.04 LTS, ordinary make/dirclean, and legacy prerequisites. The EN75xx image Makefile and host-tool source inventory exist. This is not evidence of a complete authorized update packer or verified DX3300-T1 v2 hybrid update compatibility.

### Remaining release dependency

Obtain the documented, supported custom-image packaging and authorized update procedure for the exact DX3300-T1 v2 variant (ABVY family), including model compatibility and recovery instructions. A successful normal GPL source build would establish a compilation baseline, not automatically authorize a modified Matrix update. Do not modify signature checks, extract signing secrets, or execute opaque repacking binaries to substitute for that procedure. No more duplicate component builds or general inventory scans are necessary to establish this blocker. The existing R9 artifact is retained as an offline engineering output; no flashable release is available.
