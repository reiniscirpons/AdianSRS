#!/usr/bin/env python3

"""A quick script for generating the Adian SRS associated to a 2 generator 1 relation monoid SRS.

For more details see
"Off with the head: termination provers and the word problem for 1-relation monoids"
R. Cirpons, J. D. Mitchell and F. L. Smith
In Proceedings of the 20th International Workshop on Termination (2025)
https://www.imn.htwk-leipzig.de/WST2025/proceedings/WST2025_paper_16.pdf

Latest version available at
https://github.com/reiniscirpons/AdianSRS
"""

import argparse


def adian_rewriting_system_2_generator(lhs: str, rhs: str):
    assert set(lhs + rhs) == {"a", "b"}
    gens = ["a", "b"]
    rules = []
    for word, other_word in ((lhs, rhs), (rhs, lhs)):
        for i in range(1, len(word)):
            prefix = word[:i]
            gens.append(prefix.upper())
            assert prefix != word
            for letter in ("a", "b"):
                if word[: i + 1] == prefix + letter:
                    rules.append(
                        (
                            (prefix.upper(), letter),
                            ((prefix + letter).upper(),),
                        )
                    )
                else:
                    rules.append(
                        (
                            (prefix.upper(), letter),
                            (prefix.upper(), letter.upper()),
                        )
                    )

        gens.append(word.upper())
        rules.append(((word.upper(),), tuple(other_word)))
    return gens, rules


def to_srs(lhs, rhs):
    result = ["(RULES"]
    _, rules = adian_rewriting_system_2_generator(lhs, rhs)
    for i, (rws_lhs, rws_rhs) in enumerate(rules):
        result.append(" ".join(rws_lhs) + " -> " + " ".join(rws_rhs))
        if i != len(rules) - 1:
            result[-1] += " ,"
    result.append(")")
    return "\n".join(result)


def to_ari(header, lhs, rhs):
    result = []
    result.extend(header)
    result.append("(format TRS)")
    gens, rules = adian_rewriting_system_2_generator(lhs, rhs)
    for gen in gens:
        result.append("(fun " + gen + " 1)")
    for rws_lhs, rws_rhs in rules:
        result.append(
            "(rule ("
            + " (".join(rws_lhs)
            + " x1"
            + len(rws_lhs) * ")"
            + " ("
            + " (".join(rws_rhs)
            + " x1"
            + len(rws_rhs) * ")"
            + ")"
        )
    return "\n".join(result)


if __name__ == "__main__":

    arg_parser = argparse.ArgumentParser(
        prog="generate_adian_srs.py",
        description="A program for generating an Adian SRS from a given "
        "one relation presentation (one rule Thue system) over the alphabet {a, b}.",
        epilog="Example usage:\n./generate_adian_srs.py baabaa aba",
    )
    arg_parser.add_argument(
        "lhs",
        help="The left hand side relation word, must be non-empty word over the alphabet {a, b}.",
        type=str,
    )
    arg_parser.add_argument(
        "rhs",
        help="The right hand side relation word, must be non-empty word over the alphabet {a, b}.",
        type=str,
    )
    arg_parser.add_argument(
        "--srs",
        help="Generate SRS format output. If not set, generates ARI format output instead.",
        action="store_true",
    )
    args = arg_parser.parse_args()
    lhs, rhs = args.lhs, args.rhs

    if args.srs:
        print(to_srs(lhs, rhs))
    else:
        header = [
            f"; Adian rewriting system (no substitution) < a, b | {lhs} = {rhs} >",
        ]
        print(to_ari(header, lhs, rhs))
