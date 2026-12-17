# Python

Python idioms for the clean-code rules, and the worked examples. Where an idiom below conflicts with a general rule, the idiom wins; the project's own conventions win over both.

## Idioms

- **Names**: PEP 8 casing: `snake_case` functions and variables, `PascalCase` types, `UPPER_SNAKE_CASE` module constants. A leading underscore marks a private helper.
- **Value types**: `@dataclass(frozen=True)` (or `typing.NamedTuple`) for records and small value types; `enum.Enum` for a closed set of values.
- **Money**: `decimal.Decimal`, built from strings (`Decimal("0.15")`), rounded with `quantize` at the point the domain says to round, always passing `rounding=` explicitly: the default rounds half to even.
- **Errors**: raise a specific exception type with context; catch the narrowest type you can handle; re-raise in domain terms with `raise DomainError(...) from error`. Never `except Exception:` or a bare `except:` that returns `None` or a default.
- **Missing values**: return `X | None` only when absence is a normal answer, and say so in the type; return an empty collection, never `None`, where a collection is expected.
- **Resources**: acquire with `with`, so release happens on every path.
- **Types**: `-> None` is part of the return type. Annotate a variable only where the type checker cannot infer its type, such as an empty collection (`totals: list[Decimal] = []`).
- **Mutable defaults**: never a mutable default argument (`items=[]`); default to `None` or use `field(default_factory=list)`.
- **Short names**: one-letter names only in a comprehension or a loop of a few lines over an obvious collection.
- **Conditional expressions**: `a if condition else b`, where each branch is a name or a single call.
- **Tests**: pytest, plain `assert`, `pytest.raises(..., match=...)` for errors; builders are plain functions (`a_line(...)`); `@pytest.mark.parametrize` only for rows that check the same behaviour, each row given an `id` that reads as a sentence.

## Name every step

```python
# Before: correct, but every line has to be decoded
def process_order(user, cart_total, items):
    if (
        user.is_active
        and not user.is_suspended
        and (cart_total > 100 or user.tier == "VIP")
        and len(items) > 0
        and all(i.stock > 0 for i in items)
    ):
        return cart_total * 0.85 if user.tier == "VIP" else cart_total * 0.90
    return None


# After: every step has a name, and the function reads as plain English
class Tier(Enum):
    STANDARD = "standard"
    VIP = "vip"


@dataclass(frozen=True)
class Item:
    name: str
    price: Decimal
    stock_count: int


@dataclass(frozen=True)
class User:
    name: str
    tier: Tier
    is_active: bool
    is_suspended: bool


def calculate_discounted_total(user: User, items: list[Item]) -> Decimal | None:
    cart_subtotal = sum((item.price for item in items), Decimal("0.00"))
    has_items_in_cart = len(items) > 0
    all_items_in_stock = all(item.stock_count > 0 for item in items)

    account_in_good_standing = user.is_active and not user.is_suspended
    discount_threshold = Decimal("100.00")
    exceeds_discount_threshold = cart_subtotal > discount_threshold
    is_vip_member = user.tier is Tier.VIP

    is_eligible_for_discount = (
        account_in_good_standing
        and has_items_in_cart
        and all_items_in_stock
        and (exceeds_discount_threshold or is_vip_member)
    )
    if not is_eligible_for_discount:
        return None

    vip_discount_rate = Decimal("0.15")
    standard_discount_rate = Decimal("0.10")
    applied_discount = vip_discount_rate if is_vip_member else standard_discount_rate
    discount_multiplier = Decimal("1.00") - applied_discount

    final_total = cart_subtotal * discount_multiplier
    one_cent = Decimal("0.01")
    return final_total.quantize(one_cent, rounding=ROUND_HALF_UP)
```

## Line shape

```python
# Before: an empty result doubles as "try the other source", and indices stand in for sections
chapter, section = _outline_chapter_and_section(outline, page) or _heading_chapter_and_section(headings)
section = outline[_latest_starting(outline, section_indices)].title if section_indices else None

# After: one idea per line, the fallback is a named step
chapter = _chapter_open_on(outline, page)
if chapter is None:
    return _chapter_and_section_from_headings(headings)
sections = _sections_open_on(page, chapter)
if not sections:
    return chapter.title, None
section = _last_to_start(sections)
return chapter.title, section.title
```

## Test code

```python
# Before: three concepts in one test, unexplained numbers
def test_invoice():
    assert invoice_total([Line("a", Decimal("10"), 12)]) == Decimal("136.80")
    assert invoice_total([Line("b", Decimal("5"), 1)]) == Decimal("6.00")
    with pytest.raises(ValueError):
        invoice_total([])


# After: one behaviour per test, each named for the rule it proves
def a_line(unit_price: str, quantity: int) -> Line:
    return Line(description="item", unit_price=Decimal(unit_price), quantity=quantity)


def test_order_at_bulk_threshold_gets_discount():
    bulk_order = [a_line(unit_price="10.00", quantity=BULK_DISCOUNT_THRESHOLD)]

    total = invoice_total(bulk_order)

    expected_total = Decimal("114.00")  # 10 x 10.00, less 5% bulk discount, plus 20% VAT
    assert total == expected_total


def test_order_just_above_bulk_threshold_gets_discount():
    bulk_order = [a_line(unit_price="10.00", quantity=BULK_DISCOUNT_THRESHOLD + 1)]

    total = invoice_total(bulk_order)

    expected_total = Decimal("125.40")  # 11 x 10.00, less 5% bulk discount, plus 20% VAT
    assert total == expected_total


def test_order_just_below_bulk_threshold_pays_full_price():
    small_order = [a_line(unit_price="10.00", quantity=BULK_DISCOUNT_THRESHOLD - 1)]

    total = invoice_total(small_order)

    expected_total = Decimal("108.00")  # 9 x 10.00, no discount, plus 20% VAT
    assert total == expected_total


def test_empty_invoice_is_rejected():
    with pytest.raises(ValueError, match="at least one line"):
        invoice_total([])
```
