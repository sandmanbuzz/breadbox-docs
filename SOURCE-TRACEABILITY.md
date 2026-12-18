# Source traceability ledger

This is the editorial evidence map for the Breadbox 0.2 manual. It records the implementation, tests, release notes, and owner-confirmed product decisions behind user-facing claims. It is not a substitute for testing on every supported hardware combination.

**Product baseline:** local `sandmanbuzz/breadbin` tag `v0.2`, peeled commit `ac162b47d0fc819907cce5f4ed8ba3138a3b707b` (2026-12-17). The annotated tag object is `2a8b18d24d24b0d54a54d3a8ed725336564abb1b`. The manual deliberately describes this release tag, not later development on local `main`.

**Manual branch:** local `sandmanbuzz/breadbox-docs`, branch `c/book-foundation`. GitHub `origin` is a public-facing mirror, not the source of record. No push or PR is part of this drafting pass.

**Working-tree note:** at inspection, product `main` contained unrelated pre-existing edits in `tools/hw/README.md` and `tools/hw/nibcopy.py`; they were not touched. All product claims below were checked against the immutable `v0.2` tag unless marked owner-confirmed.

## Evidence rules

- **Interface:** behavior deliberately exposed to a user or program.
- **Implementation:** behavior visible in the tagged source. A source comment can be stale; compare it with executable code and the release decision.
- **Tested:** covered by a named test in the tagged tree.
- **Observed:** documented in the 0.2 release notes or a named hardware/emulator result. State the configuration and do not generalize it.
- **Owner-confirmed:** an explicit product decision from the owner that resolves a conflict in stale source comments or old design notes.
- **Not included:** planned or experimental work intentionally excluded from this edition.

The v0.2 annotated tag says the VICE suite passed 184/184 across stock and JiffyDOS ROM configurations. Its annotation says 1049 host tests passed, while the peeled commit subject records 1047/1049 with two `test_land` failures caused by locked signing and asks for a rerun after unlock. This manual makes no claim that the host suite was fully green; the discrepancy is retained here for release-evidence follow-up.

**Documentation build (2026-12-18):** `make clean && make pdf` completed successfully from this working tree. The resulting `build/book.pdf` is a 119-page A4 PDF (452,340 bytes) with table of contents, glossary, index, and bibliography. The final log contains no unresolved references/citations or empty bibliography. Six 13.14 pt overfull-box warnings remain at table/list boundaries; visual inspection is pending. Eleven test paths cited in this ledger were checked for existence at the immutable `v0.2` tag; all eleven are present.

## Editorial decisions for this edition

| Decision | Evidence and treatment |
|---|---|
| Describe Breadbox 0.2, not a moving development branch | Pinned to `v0.2` at `ac162b47d0fc819907cce5f4ed8ba3138a3b707b`. The release notes identify the new c64fs format, eight-process limit, write-back cache, compiled BASIC, 80-column console, 1581 support, fast 1541 module, single-drive eject workflow, and known JiffyDOS write limitation. |
| UCI v1 is current and user-facing | **Owner-confirmed.** Document as an available C64 Ultimate file-storage mount, with maturity caveat and no networking claim. `src/mod/uci.s` and `docs/design/next/uci-v1.md` still contain development-only/old-status language; that language is stale and does not override the owner's release decision. Implementation and `tools/test_uci_sim.py` / `tools/test_ultimate.py` support the described filesystem operations. User-facing limits include 24-bit file positions (16 MiB), directory-list truncation after 14 characters with a `~` marker, and two transfer-reporting faults: full-disk writes can report success despite a short transfer, while read errors can appear as EOF; these are stated in the storage chapter. |
| UCI v2 is not part of the contract | **Not included.** It is planned but not yet designed; no networking or other v2 capability is promised. |
| fast v2 is not part of the contract | **Not included.** The manual documents only the 0.2 `fast` module and its actual requirements/measurements. The planned fast v2 is a later substantial storage revision. |
| BASICv3 is not part of the contract | **Not included.** The manual documents 0.2's compiled `bas` dialect and the retained legacy `basic` interpreter. |
| PAL/NTSC feature differences are not invented | **Not included.** The manual notes no unimplemented PAL/NTSC behavior or compatibility matrix. |
| The root/boot device is not fixed at drive 8 | **Owner-confirmed.** The DOS bootstrap's current device becomes the boot device and is mounted at `/`; 8 is the usual convention, not a kernel invariant. Development/test setups may boot from 9. Old comments in eject/reattach sources use drive 8 as an example and are not the product contract. |
| Formatting protects the current boot device | The command accepts secondary drive numbers 9–11; the kernel's raw disk-I/O path refuses the currently mounted boot device and any mounted drive. The manual describes the dynamic current boot device, not a hard-coded drive-8 rule. |
| Media-swap checks do not guarantee disk identity | **Owner-confirmed.** The reattach label/build checks are not guaranteed unique. The primary safety rule is to unmount the temporary volume before physical removal; a mounted volume can direct later writes to the replacement disk. |

## Chapter evidence map

| Manual section | Product evidence | Basis and qualification |
|---|---|---|
| Meet Breadbox | `README.md`, `docs/release-0.2.md`, `LICENSE`, `rootfs/`, `src/bin/init.s`, `src/kernel/main.s` | Release identity, system tiers, startup model, project lineage, and license. UCI v1 status is owner-confirmed as above. |
| Booting Breadbox | `Makefile`, `tools/mkimage.py`, boot PRG sources, `src/kernel/main.s`, `src/bin/init.s`, `docs/release-0.2.md` | Build/run targets, image creation, boot sequence, and format-2 upgrade requirement. Device 8 is shown only as the usual `LOAD` convention; substitute the selected bootstrap device. |
| Your First Session | `rootfs/home/readme`, `rootfs/etc/motd`, `rootfs/etc/help`, `src/bin/{pwd,ls,cat,mount,df,ps}.s`, `tests/test_system.py` | Supplied examples and command behavior. `/etc/help` is a short summary, not a complete `/bin` inventory. `df` reports root and `/tmp`, not every mounted volume. |
| The C64 Keyboard and Screen | `src/kernel/keytab.inc`, `src/kernel/kbd.s`, `src/bin/sh.s`, `src/bin/edit.s`, `src/mod/con80.s`, `docs/release-0.2.md` | Shifted-minus pipe key, CTRL notation, shell/editor DEL differences, editor controls, and 80-column glyph limits. |
| The Shell | `src/bin/sh.s`, `src/kernel/file.s`, `src/kernel/proc.s`, `tests/test_system.py` (`Readline`, `ShellOperators`, pipe/redirection/background tests) | Lookup, quoting, comments, wildcard behavior, completion/history, redirection, pipelines, `;`, `&&`, `||`, `$?`, background jobs, and parser limits: 127-character line, 32 tokens, 16 argv entries, 64-byte command-path buffer, and four history lines. No cursor movement/forward-delete; DEL backspaces at end of line. |
| Programs and Tools | `src/bin/*.s`, `src/pc/bas.c`, `src/pc/brun.c`, `src/pc/inc/rt.c`, `tools/{cc.py,cc_pcode.py,cx.py,pvmlink.py,mkimage.py}`, `src/pvm/`, `src/mod/*.s`, `rootfs/etc/help`, `tests/` | Installed command families and limits. `/etc/help` omits several shipped commands; `/bin` is the installed executable inventory. The 0.2 `bas` compiler is distinct from legacy `basic`. |
| Files and Directories | `src/kernel/{fs.s,file.s,proc.s}`, `src/bin/{pwd,ls,cat,cp,mv,rm,mkdir,rmdir,touch,stat}.s`, `rootfs/`, `tests/test_system.py` | Paths, cwd, directories, file operations, c64fs name limits, and CBM DOS flat-directory boundary. `touch` creates missing files; it does not update timestamps. |
| Disks and Storage | `src/kernel/{blk.s,fs.s,file.s}`, `src/bin/{mount,umount,format,cache,eject,reattach,sync,df}.s`, `src/mod/{cbm,d81,fast,uci}.s`, `tools/mkimage.py`, `docs/filesystem.md`, `docs/release-0.2.md` | Mounts, format-2 layout, CBM DOS behavior, REU RAM disk/cache, write-back timing, sync, single-drive swap, 1581 data disks, UCI v1, fast module, and known physical JiffyDOS write issue. Boot-device and media-swap qualifications are owner-confirmed. |
| Processes and Jobs | `src/kernel/{proc.s,exec.s,k.inc}`, `src/bin/{sh,ps,kill,count,sleep,exec}.s`, `tests/test_system.py` | Eight process slots, per-process descriptors, system open-file table, scheduler, signals, pipes, `exec`, jobs, and `ps`. RUN/STOP is a signal request; a user loop that never enters the kernel may not observe it promptly. |
| Worked Projects | Command sources above; `src/pc/bas.c`, `src/pc/brun.c`, `src/pc/inc/rt.c`, `src/bin/as.s`, `include/breadbin.inc`, `tools/cc.py`, `tools/test_as.py`, `tools/test_bas.py`, `tools/test_cc.py` | Examples were checked against the shipped command syntax and interfaces. `BUILD` is an unnumbered immediate compiler command, not a numbered BASIC statement. |
| Programming Overview | `tools/cc.py`, `tools/cc_pcode.py`, `tools/pvmlink.py`, `src/pvm/`, `src/bin/as.s`, `include/breadbin.inc` | On-machine assembler, native C-subset backend, p-code backend, and shared runtime. Native backend uses static locals and does not support recursion; p-code backend supports recursion. |
| 6502 Assembly | `src/bin/as.s`, `src/bin/as_ops.inc`, `include/breadbin.inc`, `tools/test_as.py` | Two-pass assembler, official NMOS 6502 mnemonic set, directives, numeric syntax, relocation behavior, and finite symbol/output limits. |
| Compiled BASIC | `src/pc/bas.c`, `src/pc/brun.c`, `src/pc/inc/rt.c`, `src/pvm/`, `tools/test_bas.py`, `tools/test_bas_rt.py`, `docs/release-0.2.md` | Microsoft-style early BASIC with strings, arrays, four-decimal fixed-point numbers, SAVE/LOAD, BUILD, `.bx`, and `brun`. It is not floating point or full Microsoft/Commodore BASIC compatibility. |
| CX Executable Format | `tools/cx.py`, `src/kernel/exec.s`, `include/breadbin.inc`, `src/mod/`, `src/pvm/` | CX formats 1/2/3, relocation tables, BSS, shared-library identity/path, module-specific header, and loader validation. `.bx` is a separate BASIC format. |
| System-Call Interface | `include/breadbin.inc`, `src/kernel/sys.s`, `src/kernel/{proc.s,exec.s,file.s,fs.s,blk.s,mem.s}`, `src/mod/` | 34-entry call table, register convention, standard descriptors, process/file/device calls, flags, and errno values. Exact call signatures are taken from the 0.2 include and implementation. |
| Kernel Modules | `src/bin/mod.s`, `src/mod/{con80,cbm,d81,fast,uci,eject,hello}.s`, `src/mod/1581.s`, `mk/modules.mk`, `tools/test_modules.py`, `tests/test_con80.py`, `tests/test_fast.py`, `tools/test_uci_sim.py` | Module loading, root restrictions, API identity, slots, and lifetimes. fast is omitted when JIFFY=0; 1581.s is LAB-only and not shipped; hello is the shipped demonstration module; eject is loaded on demand and requires the 256 KB REU workflow. |
| Boot and Startup | `src/kernel/main.s`, `src/kernel/proc.s`, `src/bin/init.s`, boot PRG sources, `rootfs/etc/` | KERNAL handoff, memory mapping, interrupt vectors, init, motd, login/shell startup, and boot-device selection. |
| Memory | `src/kernel/mem.s`, `src/kernel/k.inc`, `src/kernel/exec.s`, `src/mod/con80.s`, `src/kernel/blk.s` | User pool, process contexts, page allocation, BSS, REU bank partitioning, and 80-column bitmap memory. |
| Kernel Architecture | `src/kernel/main.s`, `src/kernel/proc.s`, `src/kernel/sys.s`, `src/kernel/file.s`, `src/kernel/blk.s`, `src/kernel/iec.s` | IRQ/scheduler model, non-preemptible kernel sections, system-call dispatch, file layer, block cache, and IEC serialization. |
| Filesystem Internals | `src/kernel/fs.s`, `src/kernel/file.s`, `src/kernel/blk.s`, `src/mod/cbm.s`, `src/mod/d81.s`, `docs/filesystem.md` | c64fs format 2 metadata, inode and directory structures, block allocation, CBM DOS backend, 1581 geometry, REU volume, and write-back behavior. |
| IEC and Drives | `src/kernel/iec.s`, `src/kernel/blk.s`, `src/mod/fast.s`, `src/mod/d81.s`, `src/mod/uci.s`, `docs/release-0.2.md` | IEC device communication, JiffyDOS, fast module measurements, 1581 data-only support, Ultimate UCI, and 1571 emulation-only qualification. |
| Hardware Compatibility | `README.md`, `docs/release-0.2.md`, `tests/test_con80.py`, `tools/test_con80_sim.py`, `tests/test_fast.py`, `tools/test_ultimate.py` | STOCK C64/STOCK 1541 baseline and named optional capabilities. Do not extrapolate emulator results to physical hardware or invent PAL/NTSC differences. |
| Command Reference | `src/bin/*.s`, `src/pc/bas.c`, `src/pc/brun.c`, `src/pc/inc/rt.c`, `rootfs/etc/help`, `Makefile` | Alphabetical 0.2 command inventory and synopsis. `init` is present but is a system process; laboratory-only tools are not part of the standard release list. |
| Configuration Reference | `rootfs/etc/{help,motd,passwd}`, `src/bin/theme.s`, `tools/mkimage.py`, `src/bin/{init,theme,passwd}.s`, `src/mod/con80.s`, `Makefile`, `mk/` | Shipped system files, account layout, theme/con80 startup settings, and build-time `JIFFY`, `CACHE`, and `NBUF` options. |
| Error Reference | `include/breadbin.inc`, `src/kernel/{file.s,fs.s,proc.s,exec.s,blk.s}`, `src/mod/` | Defined errno values and common failure paths. Error descriptions are tied to the 0.2 interface, not a claim of full POSIX errno compatibility. |
| File and Disk Formats | `src/kernel/fs.s`, `src/kernel/blk.s`, `tools/mkimage.py`, `tools/cx.py`, `src/pc/bas.c`, `src/pc/brun.c`, `src/pc/inc/rt.c`, `include/breadbin.inc` | c64fs format 2, CBM DOS, D64/D81, CX 1/2/3, `.bx`, and source/build formats. |
| Credits and Licensing | `LICENSE`, source file headers, `tools/mkimage.py`, `tools/vicetest.py`, upstream Breadbin repository, `src/mod/con80.s` font notice | Object-specific source attribution and license boundaries. The Novaterm font is credited without inventing a separate license. |
| Glossary and References | Terms are defined from the chapters above; bibliography points to the 0.2 release, upstream Breadbin, Commodore manuals, and VICE documentation. | Editorial reference aids; not independent implementation evidence. |

## Recheck before publication

- Rebuild the PDF from the exact documentation commit and record that commit in the release artifact.
- Re-run the product test suite after the two locked-signing `test_land` errors can be retried; do not copy the tag annotation's host-test count without resolving the discrepancy.
- Verify hardware-dependent claims against the exact C64, drive model/ROM, REU, Ultimate firmware, and product revision being described.
- Revisit this ledger whenever a later product tag changes command syntax, storage semantics, module availability, or ABI details.
