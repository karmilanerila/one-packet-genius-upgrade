# REPORT — One Packet, One Genius Upgrade (V1)

- Slug: u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8
- Repo: karmilanerila/one-packet-genius-upgrade
- Local dir: ~/workspace/one-packet-genius-upgrade-v1
- Built: 2026-12-08 ~07:05-07:15 WIB (after opening 07:00 WIB 8 Des 2026)

## Entry (157 chars, verified by script)

Bloom the sachet in a tablespoon of smoking sesame oil for thirty seconds, and the flat packet broth turns smoky, glossy, and suddenly worth a second packet.

## Angle

Mekanisme: bloom the flavour sachet itself in smoking sesame oil
(technique chef asli — minyak panas membangunkan rempah kering di
sachet yang tidak pernah bangun di air rebusan biasa). Takaran exact:
1 tablespoon + thirty seconds. Rantai sensorik: smoky, glossy.
Beat kedua (P1): "suddenly worth a second packet". Bukan egg/cheese/
chili oil (kriteria juri #5: fresh, past the obvious). Satu kalimat,
satu teknik, satu takaran, satu payoff.

## Best-of-20 + Strict Judge

20 variasi digenerate, dinilai atas (a) objek spesifik, (b) adegan
konkret, (c) mekanisme mengejutkan, hook 5 kata pertama, penalti
klise AI, kepatuhan format (1 kalimat <=180). Top 5: #1 bloom-sachet
(9/10), #2 garlic-chips (8.5), #5 charred-spring-onions (8),
#7 half-water brown-butter (8), #10 black-garlic-oil (8).

Pairwise head-to-head (top 5, blind): #1 menang 4-0 — bloom sachet
lebih segar dari garlic chips (topping ramen yang dikenal), lebih
transformatif dari charred onions (garnish), lebih mengejutkan dari
brown-butter glaze, dan lebih bisa dilakukan malam ini daripada
black garlic oil (butuh beli specialty oil). Varian final B dipilih
atas A: payoff "suddenly worth a second packet" = beat kedua,
lebih kuat dari "worth slurping to the last drop".

## Pairwise vs top-3 pemenang comp tertutup sekeluarga (food)

- vs food-combo #1 801930 "Spread cold Seville marmalade over sardines on hot buttered toast: the crust cracks, bitter peel slashes the oil, salt wakes the orange, and your tin opener has just made duck à l'orange." — KALAH: rantai sensorik pemenang lebih panjang (3 sensasi berurutan) dan payoff bernama (duck à l'orange) lebih kuat; kita 1 mekanisme + 2 adjektiva.
- vs upgraded-bowl #4 708854 "Clam-Garlic Vongole Noodles … can juice (70ml) + 130ml water, 3 garlic cloves sliced, 1 tbsp oil, 1 tbsp butter, 1/4 tsp chilli flak…" — KALAH TIPIS: pemenang punya 4+ takaran exact vs kita 2 (tablespoon + thirty seconds); tapi mekanisme bloom kita lebih mengejutkan daripada daftar takaran.
- vs food-combo #5 716653 "Grandma has eaten vanilla ice cream with crushed dry Indomie since 1987: salt wakes the sweet, crunch outlives the melt, and she's outlived three doctors who told her to stop." — MENANG TIPIS: bloom adalah teknik chef nyata dengan timing exact; pemenang adalah kebiasaan nostalgia yang dikenal — kriteria juri #5 (fresh trick) memihak kita.

## Gates

- Gate 0: can_submit — quota 5/hari, 40/akun, submissionCount 0 (fakta parent, live-verified); floor teoritis: gate hanya 1-180 chars UTF-8 — lolos.
- Gate 4: V1 pertama, bukan iterasi — tidak ada gain <10% yang diukur.
- Audit compliance: [AUDIT_CHECK: PASS | GATES_VERIFIED: 5/5] — Gate 1 no boilerplate/cliche; Gate 2 format 157 chars, 1 kalimat, no leak; Gate 3 benchmark vs top food (P6 sensory chain + exact measure); Gate 4 original, bukan copy pemenang; Gate 5 no spam/referral di entry (badge ?ref=h379tqrk hanya di README, syarat platform).

## Local check

- `MAKEFUN_OUTPUT_DIR=/tmp/opgu-check python3 main.py` x2: entry.txt 157 bytes/chars, mode 0644, determinism 2x identik (sha256 9eb577bf59f16b11…).
- Gate scorer: 1-180 chars UTF-8, satu kalimat, bukan whitespace-only: PASS.
- Kit `check` butuh bundle+transcripts — STOP di bundle per instruksi; parent re-bundle dari muse.db + submit.

## Submit (parent)

`node ~/workspace/makefun/kit-one-packet-genius-upgrade/cli/makefun.mjs submit --competition u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8 --repo-url https://github.com/karmilanerila/one-packet-genius-upgrade --commit <full-40-char> --title "One Packet, One Genius Upgrade" --keypair ~/workspace/makefun/makefun-keypair.json --bundle <file.tar.gz>`
