"""Modules still waiting for the Deep Agents 0.7 update, with their issue numbers.

Remove an entry in the pull request that fixes the module. The offline run fails if a
module listed here starts passing.
"""

KNOWN_FAILURES: dict[str, int] = {
    "02": 2,
    "04": 4,
    "09": 9,
    "10": 10,
    "12": 12,
    "13": 13,
    "21": 21,
    "22": 22,
    "23": 23,
}
