"""Bold and Thin versions of letters whose Regular line does not work at that weight.

All other letters use the same line from paths.txt or extra.txt in every weight.
"""


def refine(paths, weight):
    bold = weight == 700
    thin = weight == 100
    if bold:
        paths.update(
            a="M3 29Q11 24 21 24Q40 24 40 41V72 M40 44H21C8 44 0 48 0 57C0 73 29 72 40 55",
            g="M40 20V68Q40 90 19 90Q8 90 1 84 M0 45C0 16 40 15 40 45S0 75 0 45Z",
            y="M0 21L20 69 M40 21L18 76Q11 90 -1 89",
            w="M0 21L11 67H13L25 34H27L39 67H41L52 21",
            m="M0 20V72 M0 39C0 21 24 14 24 39V72 M24 39C24 21 48 14 48 39V72",
        )
    if thin:
        paths["0"] = paths["0"].replace("30V42", "29V43")
        paths["."] = "M0 63V72"
