# Worksheet 71: input list and local replay

Start at the root of this distribution, not in the directory containing this page. Use Bash, Python 3.12 or later and the standard Linux command-line utilities. Keep assertions enabled. Use a new path outside the distribution, with an existing parent. No other checkout is required.

    bash replay-w71.sh /absolute/new-w71-run

The [driver](../../replay-w71.sh) checks the original physical and price data before invoking the proof programs. It verifies both manifests below. It reconstructs the earlier file names in a new directory, runs the programmed checks and compares results/replay-logs/complete-summary.json byte for byte with the [expected summary](W71-CLEAN-SUMMARY.json). A successful run does not establish the independent [source lemmas](../../01-funded-receipts-extension/pro-prompts/pro-prompt-080/SOURCE-LEMMAS-READING.md) or give a full theorem check. See the [proof](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PROOF-READING.md), [source interfaces](WHOLE-INLET.md) and [historical comparison](RECEIPT.md).

## Numbered parts

Concatenate in the listed order. The [archive manifest](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/ARCHIVE.json) covers all 660 files and all 37 part digests. Concatenated size: 9,637,548 bytes. SHA-256: `1880846c797ff887acef5db7f5ce30340720c2561e8796a6ed51d348c95ac615`.

| Part | Bytes | SHA-256 |
|---|---:|---|
| [001](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-001) | 262144 | `c3ce52fcb1130e93a6e9b0b977d78a258d2ef7d8d15100609ff3b3c0dd020983` |
| [002](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-002) | 262144 | `a9f66665156bb12ae4d9f5c3add75f10e6590e2732e88568615a8287c64caf2f` |
| [003](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-003) | 262144 | `239ba94ff0222f4166c22d3755845e3711eb9a27f2ecbc2ed441d72f3af8d44d` |
| [004](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-004) | 262144 | `83585c215061b63bfb15de2f10686b083396773c5a3314b981407d82e8fdf970` |
| [005](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-005) | 262144 | `5f00ab4040b4cb533cd31a96cc928955f57c5680ffb49096cbdcfe7af1a69928` |
| [006](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-006) | 262144 | `2e9396df1c2d3fa4065c50b22c19adbf6d345b6aecfed20f126dcd6d8cff7ae4` |
| [007](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-007) | 262144 | `77ad6375103c21cd9d638ba4383dd8cf57012773d517c8dc9e2330aecd19c01a` |
| [008](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-008) | 262144 | `42595357c719227d371afa17d3b6b4642e359879338eb245b1ba7783f6b64f4b` |
| [009](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-009) | 262144 | `41c451e5f8e96ff0a8a97508afe2f7c80f7e355eba7e511f0623dcf96a341cc8` |
| [010](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-010) | 262144 | `058d2c33765d1a04e27d4038c4b29213288125ab9225faf8d3239007eceb12a1` |
| [011](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-011) | 262144 | `325902eb45a6e92e4b57bd237e7bd154a00a405fc971c9b042e0253012e6e159` |
| [012](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-012) | 262144 | `db5645ea2871eedbfda03fbf5b18277af249b55528cbc77a3010230dd1e47085` |
| [013](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-013) | 262144 | `0492a031aa846b4aac6ef979a6854e6c3282083bfd337cdbf08d34aadc797105` |
| [014](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-014) | 262144 | `c99a1739d52af5249c860a995f779c57519212fb432af921db45f1179a1f1757` |
| [015](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-015) | 262144 | `d5b9f38b42c0100665937c3adb980182d66d8c80ce153ca7830bf6a9f2ec0f91` |
| [016](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-016) | 262144 | `45488feec82c692c865c383a33713facb121fe6a2110aa73fca1f4b402dd4311` |
| [017](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-017) | 262144 | `8956c40e2671f36d3606184b4483cfe04fce327fbe9ffd22ed251313516eaad1` |
| [018](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-018) | 262144 | `485e4671bbcd8c823766f1b406638cec7a54018101bb5cccea61331c5a1d5bf3` |
| [019](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-019) | 262144 | `b2c98db4aae42b83ad99a6d8e7b66f59c13c1b86f27b03ee79aa67035352f414` |
| [020](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-020) | 262144 | `a9a7a15da73565b723309741fa37dd1bfaff8cc615c6fe3c2aa8dadace34d07e` |
| [021](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-021) | 262144 | `169795e805a7319b9efce02b19277e8811315c7857a9be211d62f92f922ec5c4` |
| [022](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-022) | 262144 | `0d608c1a0b642966f28fea42296cd31e2c3a96e52cf6bd7fbcc7cad947a35d12` |
| [023](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-023) | 262144 | `46c9077b9d86bbf602a53d0460e27fae09718d1555fe9f05eabd4079980d379e` |
| [024](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-024) | 262144 | `ed036a27700c7c797e40d0f365a40d2b57a8e9083620483fbc898f3c2e9ca450` |
| [025](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-025) | 262144 | `a39082b0a0f175c86f9467ed64d75efb091a4bfb9d793942938475469cbe3532` |
| [026](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-026) | 262144 | `d7f12b66416a7f26ef0bc126d2cd4ad4b356c43b41011d5da7ab60c56a67b58d` |
| [027](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-027) | 262144 | `13c8a0ecd3273f2cc67bb647e059deb1100f620697c606e3ccfa8da40970eb47` |
| [028](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-028) | 262144 | `0603d9806a94b4dd7f85e23003237cc5be28408908db565f67aa32bfc80c530d` |
| [029](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-029) | 262144 | `fb3d196369220b3502bc60e7b25d925bbbf761cd0bf43f3e15017eb37ba5b7b7` |
| [030](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-030) | 262144 | `e241bdcf9f4fc69aab3dd29dc213b227fe29a9c1f25868b26345ae0662efcde7` |
| [031](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-031) | 262144 | `97ce6900353f01dd6676eae90d6de73b418cae931278c02addec35a28d804781` |
| [032](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-032) | 262144 | `20b25546d9ef0c42c55664e2cb4b4dd2dbea8e5d7d2fcafaba9199562b87b454` |
| [033](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-033) | 262144 | `7b8d85c7ef9185a538ae856efe64c6267950a250b8aa06e55c41541a9ac1e901` |
| [034](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-034) | 262144 | `8a769ff273d3d011f35fdd1ec26531dd652d24e2d35085ebe3a99e2a2f3adab2` |
| [035](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-035) | 262144 | `02dfc6ec7e416cc74eff476da7fc51490222bd273e103f0f53c32af6e16bcd8c` |
| [036](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-036) | 262144 | `6e4cab9880e4dd9833eea35c790d82fb1664f344dafbd57a836a2795a723a3c0` |
| [037](../../01-funded-receipts-extension/pro-prompts/pro-prompt-071/PRO71-ORIGINAL-COMPLETE.tgz.part-037) | 200364 | `dc1fafd8a9ddffa41eb7bb416d59f505d7903ff56b55df4c0edd881537baedf5` |

## Earlier inputs

The 41 inputs comprise 48 distinct files. For a split input the part number gives concatenation order. Each link names the physical file by its entire SHA-256 digest. The original source map and the joined archive digests are in proof/prior-archives.json inside the numbered archive; that file has SHA-256 `7f918cf0269188d0844049319c919cfd33048fb80fddaa47e07ce3f8cfdcfa83`. The [standalone manifest](W71-BUNDLE.SHA256SUMS) covers all 697 prepared files, including the 48 inputs. Its SHA-256 is `49b05b41a51db63fc0b5648cab26a52969588cc06c36a6a9aecc5b1769995dfc`.

| Item | Name | Part | Bytes | SHA-256 and file |
|---:|---|---|---:|---|
| 1 | `PRO71-ORIGINAL-WIDTH-EXITS-AND-ATLAS.tgz` | 1/1 | 204528 | [`7b94176a688ef4fa8084b8ccfbad7868663eae0825e67d2fd35743b65e566c35`](replay-data/7b94176a688ef4fa8084b8ccfbad7868663eae0825e67d2fd35743b65e566c35) |
| 2 | `PRO71-1017-ORIGINAL-A28-PAID-INTERVAL.tgz` | 1/1 | 51183 | [`5cbe8d3c2444c6f5c35c20ea745549ef3fc5888c8b49e4964b7f40ee2be38f9e`](replay-data/5cbe8d3c2444c6f5c35c20ea745549ef3fc5888c8b49e4964b7f40ee2be38f9e) |
| 3 | `PRO71-1200-ORIGINAL-WARM-57-NARROW-HAND.tgz` | 1/1 | 4129 | [`4db67b8c7a64f69b8f1cf8a8489429a0df462383ea541167e2a44a36f48d39e3`](replay-data/4db67b8c7a64f69b8f1cf8a8489429a0df462383ea541167e2a44a36f48d39e3) |
| 4 | `PRO71-1200-WHOLE-ORIGINAL-IMMUTABLE-WARM-57-JOIN.tgz` | 1/1 | 13118 | [`38e51424da67afee97f8f27237984b4bdf316b41b9f5623efad2b2b187932a15`](replay-data/38e51424da67afee97f8f27237984b4bdf316b41b9f5623efad2b2b187932a15) |
| 5 | `PRO71-1250-WHOLE-ORIGINAL-247-STOCK-HAND.tgz` | 1/1 | 8433 | [`df0fcc4ecad8ee19c80e31847dcf1f91c6ebf2acbc3e38bd541d92524a66ffaa`](replay-data/df0fcc4ecad8ee19c80e31847dcf1f91c6ebf2acbc3e38bd541d92524a66ffaa) |
| 6 | `PRO71-535-557-618-629-MOVABLE-SPOKE-INTERVAL.tgz` | 1/1 | 12456 | [`5273a11eb50bb01c057e55602642ed9816d226ec3fad431044170671fecdfdfe`](replay-data/5273a11eb50bb01c057e55602642ed9816d226ec3fad431044170671fecdfdfe) |
| 7 | `PRO71-621-WHOLE-862-J67-WARM-HUB-HAND.tgz` | 1/1 | 10397 | [`62d6d5695db0f1902d3da89ec9abfe12e332223e6facade80afa7d67513c40ce`](replay-data/62d6d5695db0f1902d3da89ec9abfe12e332223e6facade80afa7d67513c40ce) |
| 8 | `PRO71-754-839-ORIGINAL-NARROW-W-BRIDGE.tgz` | 1/1 | 3976 | [`5ecebf8856c254272a85c992275e345fa1053c83d85276aaa8ab664b78618b71`](replay-data/5ecebf8856c254272a85c992275e345fa1053c83d85276aaa8ab664b78618b71) |
| 9 | `PRO71-760-845-935-TWIN-SHELF-INTERVAL.tgz` | 1/1 | 51801 | [`064a93e49f043a25d703c97a1f7032ade419e53cd93ad6585cd912cfbba878f0`](replay-data/064a93e49f043a25d703c97a1f7032ade419e53cd93ad6585cd912cfbba878f0) |
| 10 | `PRO71-763-848-THREE-W-COMMON-INTERVAL.tgz` | 1/2 | 144000 | [`229f3a1238eda57199881cbd24a44c8a2ff692c30a1c476a2d556741223f448a`](replay-data/229f3a1238eda57199881cbd24a44c8a2ff692c30a1c476a2d556741223f448a) |
| 10 | `PRO71-763-848-THREE-W-COMMON-INTERVAL.tgz` | 2/2 | 135245 | [`cd60340e382852e9baf6bfda1f385a12e01494bd6c4be01923a9dd73b371af92`](replay-data/cd60340e382852e9baf6bfda1f385a12e01494bd6c4be01923a9dd73b371af92) |
| 11 | `PRO71-779-856-978-COMMON-LAST-W-INTERVAL.tgz` | 1/1 | 18429 | [`349e2183be670ed203b4ee651fdd76556f1988258aff5ddf84afaea3278f45b0`](replay-data/349e2183be670ed203b4ee651fdd76556f1988258aff5ddf84afaea3278f45b0) |
| 12 | `PRO71-779-FIVE-MODES-AND-K-VETO.tgz` | 1/1 | 7198 | [`18c03088f434b1dab68ba9e3c3d5bbb48a65fa78d85d10ef50c0638898b7a65c`](replay-data/18c03088f434b1dab68ba9e3c3d5bbb48a65fa78d85d10ef50c0638898b7a65c) |
| 13 | `PRO71-832-WHOLE-ORIGINAL-IMMUTABLE-WARM-36-JOIN.tgz` | 1/1 | 9870 | [`602a1389e9ddca61e7921b54bb23e49cf3d600f245cfd50331b89ddc93026c40`](replay-data/602a1389e9ddca61e7921b54bb23e49cf3d600f245cfd50331b89ddc93026c40) |
| 14 | `PRO71-840-WHOLE-ORIGINAL-36-37-TRANSVERSE-JOIN.tgz` | 1/1 | 27572 | [`24a5d8ca7e646fb1be185928747ec6c3a975d1e6a5eb38ff8560629ab151b77e`](replay-data/24a5d8ca7e646fb1be185928747ec6c3a975d1e6a5eb38ff8560629ab151b77e) |
| 15 | `PRO71-862-WHOLE-ORIGINAL-WARM-67-EXACT-JOIN.tgz` | 1/1 | 26975 | [`744acbd0b98599ce11a700c588838112799b9823f874948a7d9465b2bff52a4a`](replay-data/744acbd0b98599ce11a700c588838112799b9823f874948a7d9465b2bff52a4a) |
| 16 | `PRO71-927-931-964-969-THREE-W-COMMON-INTERVAL.tgz` | 1/2 | 144000 | [`a77c3bb1eab46af6bbc63ad563584f5123a7fe1e14bf06a4893b9f7a0d8f81c8`](replay-data/a77c3bb1eab46af6bbc63ad563584f5123a7fe1e14bf06a4893b9f7a0d8f81c8) |
| 16 | `PRO71-927-931-964-969-THREE-W-COMMON-INTERVAL.tgz` | 2/2 | 112364 | [`583c7bbd6231dbb3d0e865e7d8edd6d17c2028cfcc27c092b17a7bae1962c4b1`](replay-data/583c7bbd6231dbb3d0e865e7d8edd6d17c2028cfcc27c092b17a7bae1962c4b1) |
| 17 | `PRO71-932-SEVEN-BOOK-TWO-TRANSVERSE-HAND-GATES.tgz` | 1/1 | 4445 | [`e380c254bd5c3857578a17e2fb13b867b5d44b158835a0b87433938c81044dcb`](replay-data/e380c254bd5c3857578a17e2fb13b867b5d44b158835a0b87433938c81044dcb) |
| 18 | `PRO71-940-977-ORIGINAL-COLD-B28-INTERVAL.tgz` | 1/1 | 16974 | [`799d01cc07bfd0245a840cb2260c6ff9b573bf30289f5ca11bef7e00df84f5b0`](replay-data/799d01cc07bfd0245a840cb2260c6ff9b573bf30289f5ca11bef7e00df84f5b0) |
| 19 | `PRO71-941-PAIRLESS-PRIORITY-ORIGINAL-HAND.tgz` | 1/1 | 6947 | [`159fa19143a41d556598befdec33566b95843eda28d42de863e119fe565960fa`](replay-data/159fa19143a41d556598befdec33566b95843eda28d42de863e119fe565960fa) |
| 20 | `PRO71-945-980-1019-1020-1028-1029-THREE-W-COMMON-INTERVAL.tgz` | 1/2 | 144000 | [`8fb150964f0d2e7ac013a8b2285fe2071ca5414054deffcd1d034f18792e5cff`](replay-data/8fb150964f0d2e7ac013a8b2285fe2071ca5414054deffcd1d034f18792e5cff) |
| 20 | `PRO71-945-980-1019-1020-1028-1029-THREE-W-COMMON-INTERVAL.tgz` | 2/2 | 136387 | [`ddc16dee9b8ae31c2e74e44c0d53dfdbaeaccdb39a832a8c786c3aefe2e5b06c`](replay-data/ddc16dee9b8ae31c2e74e44c0d53dfdbaeaccdb39a832a8c786c3aefe2e5b06c) |
| 21 | `PRO71-985-WHOLE-ORIGINAL-COLD-A48-EXACT-TRANSPORT.tgz` | 1/1 | 9545 | [`b6156d5ca4a68c45593673ff67ebe56c0e89c71b75392a448ca805f3e31b805d`](replay-data/b6156d5ca4a68c45593673ff67ebe56c0e89c71b75392a448ca805f3e31b805d) |
| 22 | `PRO71-987-WHOLE-ORIGINAL-WARM-56-EXACT-JOIN.tgz` | 1/1 | 34401 | [`de0405059d55ce85068d98afb07f44e2bc1eb6b4bb1c98d123ff02cad972fe67`](replay-data/de0405059d55ce85068d98afb07f44e2bc1eb6b4bb1c98d123ff02cad972fe67) |
| 23 | `PRO71-ACTUAL-CROSSED-SHELVES-NEW-W-JOIN.tgz` | 1/1 | 4555 | [`8c146b72b9b5562cc3194af27192cca9ac2c1be9f2949526833f3379bbd35d09`](replay-data/8c146b72b9b5562cc3194af27192cca9ac2c1be9f2949526833f3379bbd35d09) |
| 24 | `PRO71-ACTUAL-TYPED-PRO63-23-MARKED-TRANSPORT.tgz` | 1/1 | 9400 | [`e6fb83a846362c9cb6f0124b96b184e8ca598f53212b75017dcc0e5211b95ef0`](replay-data/e6fb83a846362c9cb6f0124b96b184e8ca598f53212b75017dcc0e5211b95ef0) |
| 25 | `PRO71-BALANCED-SHELVES-AND-MIXED-THREE-HAND.tgz` | 1/1 | 10165 | [`8d4c0dd1da7c68a1fe21b52f65e5541dd83fcc2bb687692d488bae9682218ab4`](replay-data/8d4c0dd1da7c68a1fe21b52f65e5541dd83fcc2bb687692d488bae9682218ab4) |
| 26 | `PRO71-FIVE-MORE-ACTUAL-NARROW-SWAPS.tgz` | 1/1 | 3010 | [`8ad6e3e441d934e3b11e30c94cf0c2fcf4a260f33b90fc2907c47be7e08cad66`](replay-data/8ad6e3e441d934e3b11e30c94cf0c2fcf4a260f33b90fc2907c47be7e08cad66) |
| 27 | `PRO71-LEX-CYCLES-AND-978-PARALLEL-CUTS.tgz` | 1/1 | 10608 | [`4a38e5433a6749994d27d8f36d26a9e3697dbe35baba529e10227f22653c940c`](replay-data/4a38e5433a6749994d27d8f36d26a9e3697dbe35baba529e10227f22653c940c) |
| 28 | `PRO71-NARROW-ACTUAL-CASH-TWO-MORE-HAND.tgz` | 1/1 | 5900 | [`cdef3424e46a85230ec22bb3e20e2e68fcb8a4399b3829a77ccda0ab9f306e5f`](replay-data/cdef3424e46a85230ec22bb3e20e2e68fcb8a4399b3829a77ccda0ab9f306e5f) |
| 29 | `PRO71-NARROW-BANK-AVOIDANCE-ORIGINAL-HAND.tgz` | 1/1 | 4210 | [`0c2bb286073dfc752e02a455f9a75ea3f3440b293f242a0bce682bd3aa01336b`](replay-data/0c2bb286073dfc752e02a455f9a75ea3f3440b293f242a0bce682bd3aa01336b) |
| 30 | `PRO71-NARROW-WARM48-ORIGINAL-HAND.tgz` | 1/1 | 5054 | [`f0b76223b6eb5e3890ca3edeb40f12657f1b2b57fd383161163ae7f31f5fc3c0`](replay-data/f0b76223b6eb5e3890ca3edeb40f12657f1b2b57fd383161163ae7f31f5fc3c0) |
| 31 | `PRO71-ORIGINAL-0930-COLD-SHELF-INTERVAL.tgz` | 1/1 | 55521 | [`dd0bb4aa54a05e8141094ede8f0828f9d35f8e2b78cf5eded9fe0c2b7f6dc49d`](replay-data/dd0bb4aa54a05e8141094ede8f0828f9d35f8e2b78cf5eded9fe0c2b7f6dc49d) |
| 32 | `PRO71-ORIGINAL-0968-IMMUTABLE-0930-INTERVAL.tgz` | 1/1 | 2910 | [`3eee1aeb08f4d850aa9a1a2d3e1071489414d69a7bd2f0d0025008a50a388e2f`](replay-data/3eee1aeb08f4d850aa9a1a2d3e1071489414d69a7bd2f0d0025008a50a388e2f) |
| 33 | `PRO71-ORIGINAL-1110-COLD-SHELF-MENU.tgz` | 1/1 | 140468 | [`da89a8f6cd16bf64772a6ed75ac8b85428da463931115e325a73a900db391680`](replay-data/da89a8f6cd16bf64772a6ed75ac8b85428da463931115e325a73a900db391680) |
| 34 | `PRO71-ORIGINAL-37-COLD-SHELF-BOOKS.tgz` | 1/1 | 13363 | [`ac948dfc29ace7833319f70e1502630dd93881d0a7b574ddf66cf4a55ea6cf1d`](replay-data/ac948dfc29ace7833319f70e1502630dd93881d0a7b574ddf66cf4a55ea6cf1d) |
| 35 | `PRO71-ORIGINAL-FOUR-MORE-W-INTERVALS.tgz` | 1/1 | 7525 | [`04099df8c1e12b36e651749eb8be7233f2df01bc9b50af8243966cdfa1fdbbb0`](replay-data/04099df8c1e12b36e651749eb8be7233f2df01bc9b50af8243966cdfa1fdbbb0) |
| 36 | `PRO71-ORIGINAL-FOUR-NEXT-COLD-SHELF-BOOKS.tgz` | 1/1 | 4120 | [`bf7858dc72aa801f507d453d08c96da78762f85c4d06cf49502dc35a4ea34879`](replay-data/bf7858dc72aa801f507d453d08c96da78762f85c4d06cf49502dc35a4ea34879) |
| 37 | `PRO71-ORIGINAL-THREE-W-COMMON-INTERVAL.tgz` | 1/1 | 14317 | [`17584d5d7ac29fb1747f758a57812a9199e23f441bd7b9b50812d97e8f7549e5`](replay-data/17584d5d7ac29fb1747f758a57812a9199e23f441bd7b9b50812d97e8f7549e5) |
| 38 | `PRO71-REAL-056237-IMMUTABLE-TRANSPORT-HAND.tgz` | 1/1 | 5038 | [`93f6d8661b7d7c34c9c95dc2163904d549493b0c7d01f56579a389461c08ad63`](replay-data/93f6d8661b7d7c34c9c95dc2163904d549493b0c7d01f56579a389461c08ad63) |
| 39 | `PRO63-BOTH-REPEATING-86-SUPPLEMENT.tgz` | 1/4 | 216000 | [`98a2fae45a2be8ac71e015088cb0968b6506528bf87bdb6fde1c963970769a88`](replay-data/98a2fae45a2be8ac71e015088cb0968b6506528bf87bdb6fde1c963970769a88) |
| 39 | `PRO63-BOTH-REPEATING-86-SUPPLEMENT.tgz` | 2/4 | 216000 | [`9be3c5b880cc7017f18a25a546c9e09ebad1badaa5d32e60c869fd5a3d452f0e`](replay-data/9be3c5b880cc7017f18a25a546c9e09ebad1badaa5d32e60c869fd5a3d452f0e) |
| 39 | `PRO63-BOTH-REPEATING-86-SUPPLEMENT.tgz` | 3/4 | 216000 | [`891390a62bab98a950e337f800faeb04e70312f0809530eb3131af5bb16fa6c1`](replay-data/891390a62bab98a950e337f800faeb04e70312f0809530eb3131af5bb16fa6c1) |
| 39 | `PRO63-BOTH-REPEATING-86-SUPPLEMENT.tgz` | 4/4 | 210850 | [`827807e8ec49006a539498f95e6951257ac93a9ed25bd81f155565d0ae295878`](replay-data/827807e8ec49006a539498f95e6951257ac93a9ed25bd81f155565d0ae295878) |
| 40 | `PRO63-BOTH-REPEATING-98-SUPPLEMENT.tgz` | 1/2 | 216000 | [`b56fef4981108853629c4907b75f7a2f91473abb2cf1024efb0a5594d4ef4f0f`](replay-data/b56fef4981108853629c4907b75f7a2f91473abb2cf1024efb0a5594d4ef4f0f) |
| 40 | `PRO63-BOTH-REPEATING-98-SUPPLEMENT.tgz` | 2/2 | 11402 | [`abce1cfa29e436aeb32e3496316fc75728edc38d7231f72277b4d347ee6d3600`](replay-data/abce1cfa29e436aeb32e3496316fc75728edc38d7231f72277b4d347ee6d3600) |
| 41 | `PRO70-FIRST-THREE-ORIGINAL-SECTORS.tgz` | 1/1 | 78420 | [`2f71e9326e35967a5acefebe814bdbfa5db4a4fa1049839ec46020a43620885c`](replay-data/2f71e9326e35967a5acefebe814bdbfa5db4a4fa1049839ec46020a43620885c) |
