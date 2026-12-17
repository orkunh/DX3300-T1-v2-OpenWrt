# DX3300-T1 v2 Matrix V17 hardware baseline

## Preserve working behavior
- The device owner reports Matrix V17 runs on their DX3300-T1 v2, with Ethernet-to-Wi-Fi sharing working.
- Preserve the original OEM kernel, radio and DSL drivers, calibration, NAND handling, and local management access.

## DSL
- The owner recalls achieving stable DSL synchronization after an earlier manual test involving `nas9`. Exact initialization commands are not yet recovered; do not treat this as verified automatic startup or a working PPPoE session.
- December 15 terminal record shows VDSL2 Annex B, 64/65B PTM, 79815/20478 kbit/s, zero reported CRC/FEC/HEC errors at the recorded instant, and 16 seconds active time.
- That record shows PPPoE discovery failing on `nas10` and `nas10.35` (PADO timeout). VLAN 35 on `nas9` remains a candidate for device-side validation, not a proven configuration.
- `mt7510ptm.ko` exists in the recorded 3.18.21 module directory; presence does not establish activation or required sequencing.
- Do not replace the working synchronization path or hard-code a new WAN default until the prior initialization sequence is recovered and validated.

## Wireless
- Earlier device logs demonstrate association on apcli0 (2.4 GHz) and apclii0 (5 GHz). Association alone does not prove IPv4 forwarding, DHCP, or stable client Internet access.
- The prior V3 script selected a radio by channel, but its log also reports gateway-unreachable failure. Treat that script as experimental rather than a known-good runtime fix.
- Original Matrix backhaul script is fixed to apcli0. Plan separate single-uplink band selection, without altering existing LAN or firewall policy globally.

## Current build status
- GPL archive verified by SHA-256; OEM component names and Matrix reference inventory compared.
- Matrix network selection UI patch passed Lua syntax and network-name encoding tests in workflow run 50126164694.
- No device-side test of this patch and no installable new BIN have been verified.

## OEM PTM source findings (run 50127948767)
- GPL `target/linux/en75xx/base-files-econet/etc/init.d/rcS`, lines 618–620, contains consecutive DMT and PTM module initialization followed by bringing up nas8. The miniboot counterpart has the same sequence at lines 585–587.
- The same rcS mentions nas10 in a separate branch. The scan did not locate the earlier device-specific nas9 initialization sequence. Do not assume nas8, nas9 and nas10 are interchangeable.
- Add a read-only LuCI diagnostic for synchronization, PTM module presence and interface counters before changing active WAN settings. A detected interface or synchronized line does not demonstrate PPPoE connectivity.

## Recovered December 15 manual test
- Prior conversation records identify manual `insmod /lib/modules/3.18.21/mt7510ptm.ko` as successful: nas8/nas9 appeared and PTM RX/TX initialized.
- A subsequent recorded attempt used nas8.35 and failed PPPoE discovery; the owner separately recalls nas9 as the successful DSL test. Do not conflate line synchronization with Internet access or treat either NAS interface as proven WAN default.
- Stage optional, idempotent PTM initialization after DMT and DSL synchronization are present. Do not unload existing modules or automatically migrate WAN. Live validation remains required.
