# Adian SRS utilities

This repo contains a collection of tools, data and talks relating to the string
rewriting system (SRS) formulation of Adian's algorithm.
For more details see

> "Off with the head: termination provers and the word problem for 1-relation monoids"
> R. Cirpons, J. D. Mitchell and F. L. Smith
> In Proceedings of the 20th International Workshop on Termination (2025)
> URL: https://www.imn.htwk-leipzig.de/WST2025/proceedings/WST2025_paper_16.pdf

The accompanying talk is available in the talks directory of this repo:
[./talks/2025_09_03_Off_with_the_head.pdf](./talks/2025_09_03_Off_with_the_head.pdf).

Bug reports, suggestions and contributions appreciated.

## Hard Adian SRS instances

The `./ari/` and `./srs/` folders of this repo contain respectively
[`ARI` format](https://project-coco.uibk.ac.at/ARI/trs.php) and `SRS` format
instances of Adian SRS with interesting properties.

## Adian SRS conversion script

The `generate_adian_srs.py` file is a standalone Python3 script which can be used
to generate an Adian SRS instance given the two relation words of a 1-relation
monoid presentation (equivalently a 1-rule Thue system) over the alphabet
`{a, b}`. Example usage and output:

```bash
$ ./generate_adian_srs.py baabaa aba
; Adian rewriting system (no substitution) < a, b | baabaa = aba >
(format TRS)
(fun a 1)
(fun b 1)
(fun B 1)
(fun BA 1)
(fun BAA 1)
(fun BAAB 1)
(fun BAABA 1)
(fun BAABAA 1)
(fun A 1)
(fun AB 1)
(fun ABA 1)
(rule (B (a x1)) (BA x1))
(rule (B (b x1)) (B (B x1)))
(rule (BA (a x1)) (BAA x1))
(rule (BA (b x1)) (BA (B x1)))
(rule (BAA (a x1)) (BAA (A x1)))
(rule (BAA (b x1)) (BAAB x1))
(rule (BAAB (a x1)) (BAABA x1))
(rule (BAAB (b x1)) (BAAB (B x1)))
(rule (BAABA (a x1)) (BAABAA x1))
(rule (BAABA (b x1)) (BAABA (B x1)))
(rule (BAABAA x1) (a (b (a x1))))
(rule (A (a x1)) (A (A x1)))
(rule (A (b x1)) (AB x1))
(rule (AB (a x1)) (ABA x1))
(rule (AB (b x1)) (AB (B x1)))
(rule (ABA x1) (b (a (a (b (a (a x1)))))))
```

By default, the tool outputs a SRS in the [`ARI` format](https://project-coco.uibk.ac.at/ARI/trs.php),
however specifying the `--srs` flag will make it output and SRS format instance instead:

```bash
$ ./generate_adian_srs.py --srs baabaa aba
(RULES
B a -> BA ,
B b -> B B ,
BA a -> BAA ,
BA b -> BA B ,
BAA a -> BAA A ,
BAA b -> BAAB ,
BAAB a -> BAABA ,
BAAB b -> BAAB B ,
BAABA a -> BAABAA ,
BAABA b -> BAABA B ,
BAABAA -> a b a ,
A a -> A A ,
A b -> AB ,
AB a -> ABA ,
AB b -> AB B ,
ABA -> b a a b a a
)
```
