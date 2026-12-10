"""Password generation logic (no UI). Uses the `secrets` module (CSPRNG)."""
import math
import secrets
import string

MIN_LENGTH = 4
MAX_LENGTH = 128
AMBIGUOUS = set("O0oIl1|`'\"")


def build_pools(lower=True, upper=True, digits=True, symbols=True, exclude_ambiguous=False):
    pools = []
    if lower:
        pools.append(string.ascii_lowercase)
    if upper:
        pools.append(string.ascii_uppercase)
    if digits:
        pools.append(string.digits)
    if symbols:
        pools.append(string.punctuation)
    if exclude_ambiguous:
        pools = ["".join(c for c in p if c not in AMBIGUOUS) for p in pools]
    return [p for p in pools if p]


def generate(length=16, lower=True, upper=True, digits=True, symbols=True, exclude_ambiguous=False):
    """Return one password. Guarantees at least one char of each selected type."""
    pools = build_pools(lower, upper, digits, symbols, exclude_ambiguous)
    if not pools:
        raise ValueError("no_types")
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError("length")
    if length < len(pools):
        raise ValueError("length_short")
    chars = [secrets.choice(p) for p in pools]
    alphabet = "".join(pools)
    chars += [secrets.choice(alphabet) for _ in range(length - len(chars))]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def entropy_bits(length, lower=True, upper=True, digits=True, symbols=True, exclude_ambiguous=False):
    size = len("".join(build_pools(lower, upper, digits, symbols, exclude_ambiguous)))
    return round(length * math.log2(size), 1) if size > 1 else 0.0


def strength_key(bits):
    if bits < 40:
        return "strength_weak"
    if bits < 60:
        return "strength_fair"
    if bits < 100:
        return "strength_strong"
    return "strength_very_strong"
