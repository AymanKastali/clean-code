# Go

Go idioms for the clean-code rules, and the worked examples. Where an idiom below conflicts with a general rule, the idiom wins; the project's own conventions win over both. `gofmt` decides formatting.

## Idioms

- **Names**: `MixedCaps`; an initial capital exports. Initialisms keep one case (`userID`, `HTTPClient`). The package name is part of every exported name, so don't repeat it (`invoice.Total`, not `invoice.InvoiceTotal`). Getters have no `Get` prefix (`Owner()`); one-method interfaces are named for the method plus `-er` (`Reader`).
- **Short names**: name length grows with scope. Short names are idiomatic and are not findings in these cases:
  - method receivers (`s *Store`)
  - indexes (`i`)
  - the conventional `err`, `ctx`, `t`, `w`, `r`, `ok`
  - `got`/`want`/`tt` in tests

  A loop variable over domain objects is still named for what it holds (`line`, never `l`), and so is a parameter that lives beyond a few lines.
- **Errors**: errors are values, returned last. The guard clause is `if err != nil { return ..., fmt.Errorf("price product %q: %w", productID, err) }`: add context, wrap with `%w`. Define sentinel errors (`var ErrEmptyInvoice = errors.New(...)`) or error types, and check them with `errors.Is`/`errors.As`; that is how a caller handles the narrowest error. Never discard an error with `_`. `panic` only for programmer errors that cannot happen, never for input.
- **Missing values**: return `(value, bool)` or `(value, error)`, not a nil pointer that means "not found". A nil slice is an empty collection and is fine to return.
- **Value types**: a named type gives a primitive a meaning (`type Cents int64`); a struct is a record; a `NewX` constructor validates when the zero value is not valid.
- **Money**: the standard library has no decimal type. Use integer minor units (`Cents`) or the decimal library the project already uses. Integer division truncates, so rounding is a named decision in one function, never a side effect of `/`.
- **Conditional expressions**: Go has none. Assign the default, then override it in a guard (`rate := standardRate; if isVIP { rate = vipRate }`), or call a small function that returns the choice.
- **Interfaces**: small, defined by the consumer that needs them, next to that consumer. Accept interfaces, return concrete types.
- **Resources**: `defer` the release right after a successful acquire.
- **Concurrency**: `ctx context.Context` is the first parameter of anything that blocks or does I/O. Whoever starts a goroutine owns how it stops. Share memory by communicating over channels, or keep a mutex next to the data it guards.
- **Comments**: every exported name has a doc comment that starts with the name.
- **Tests**: the standard `testing` package. A table-driven test with `t.Run` is one concept per test when every row checks the same behaviour; each row's name reads as a sentence. `t.Fatalf` when the test cannot go on, `t.Errorf` otherwise; test helpers call `t.Helper()`.

## Name every step

```go
// Before: correct, but every line has to be decoded
func ProcessOrder(u User, cartTotal float64, items []Item) (float64, bool) {
	if u.IsActive && !u.IsSuspended && (cartTotal > 100 || u.Tier == "VIP") && len(items) > 0 && allInStock(items) {
		if u.Tier == "VIP" {
			return cartTotal * 0.85, true
		}
		return cartTotal * 0.90, true
	}
	return 0, false
}

// After: every step has a name, and the function reads as plain English

// Cents is an amount of money in hundredths of the currency unit.
type Cents int64

// Item is a product in the cart.
type Item struct {
	Name       string
	Price      Cents
	StockCount int
}

// Tier is a customer's membership level.
type Tier string

// TierVIP is the membership level that always qualifies for the larger discount.
const TierVIP Tier = "VIP"

// User is the customer placing the order.
type User struct {
	Name        string
	Tier        Tier
	IsActive    bool
	IsSuspended bool
}

const (
	discountThreshold       Cents = 100_00
	vipDiscountPercent            = 15
	standardDiscountPercent       = 10
)

// DiscountedTotal returns the cart total after the user's discount,
// and false when the user is not eligible for one.
func DiscountedTotal(user User, items []Item) (Cents, bool) {
	cartSubtotal := subtotalOf(items)
	hasItemsInCart := len(items) > 0
	allItemsInStock := allInStock(items)

	accountInGoodStanding := user.IsActive && !user.IsSuspended
	exceedsDiscountThreshold := cartSubtotal > discountThreshold
	isVIPMember := user.Tier == TierVIP

	isEligibleForDiscount := accountInGoodStanding &&
		hasItemsInCart &&
		allItemsInStock &&
		(exceedsDiscountThreshold || isVIPMember)
	if !isEligibleForDiscount {
		return 0, false
	}

	appliedDiscountPercent := standardDiscountPercent
	if isVIPMember {
		appliedDiscountPercent = vipDiscountPercent
	}
	discount := percentOf(cartSubtotal, appliedDiscountPercent)
	return cartSubtotal - discount, true
}

func subtotalOf(items []Item) Cents {
	var subtotal Cents
	for _, item := range items {
		subtotal += item.Price
	}
	return subtotal
}

func allInStock(items []Item) bool {
	for _, item := range items {
		if item.StockCount <= 0 {
			return false
		}
	}
	return true
}

// percentOf rounds half up to the nearest cent; amount is never negative.
func percentOf(amount Cents, percent int) Cents {
	const percentDivisor = 100
	return (amount*Cents(percent) + percentDivisor/2) / percentDivisor
}
```

## Line shape

```go
// Before: an empty result doubles as "try the other source", and the reader has to spot it
chapter, section := chapterAndSectionFromOutline(outline, page)
if chapter == "" {
	chapter, section = chapterAndSectionFromHeadings(headings)
}
return chapter, section

// After: one idea per line, the fallback is a named step
chapter, found := chapterOpenOn(outline, page)
if !found {
	return chapterAndSectionFromHeadings(headings)
}
sections := sectionsOpenOn(page, chapter)
if len(sections) == 0 {
	return chapter.Title, ""
}
section := lastToStart(sections)
return chapter.Title, section.Title
```

## Test code

```go
// Before: three concepts in one test, unexplained numbers
func TestInvoice(t *testing.T) {
	if got, _ := invoice.Total([]invoice.Line{{"a", 1000, 12}}); got != 13680 {
		t.Error(got)
	}
	if got, _ := invoice.Total([]invoice.Line{{"b", 500, 1}}); got != 600 {
		t.Error(got)
	}
	if _, err := invoice.Total(nil); err == nil {
		t.Error("no error")
	}
}

// After: one behaviour per test, each row named for the rule it proves

func aLine(unitPrice invoice.Cents, quantity int) invoice.Line {
	return invoice.Line{Description: "item", UnitPrice: unitPrice, Quantity: quantity}
}

func TestBulkDiscountAppliesFromThreshold(t *testing.T) {
	const unitPrice invoice.Cents = 10_00
	tests := []struct {
		name      string
		quantity  int
		wantTotal invoice.Cents
	}{
		{"just below threshold pays full price", invoice.BulkDiscountThreshold - 1, 108_00}, // 9 x 10.00, no discount, plus 20% VAT
		{"at threshold gets discount", invoice.BulkDiscountThreshold, 114_00},               // 10 x 10.00, less 5%, plus 20% VAT
		{"just above threshold gets discount", invoice.BulkDiscountThreshold + 1, 125_40},   // 11 x 10.00, less 5%, plus 20% VAT
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			order := []invoice.Line{aLine(unitPrice, tt.quantity)}

			total, err := invoice.Total(order)

			if err != nil {
				t.Fatalf("invoice.Total() error = %v", err)
			}
			if total != tt.wantTotal {
				t.Errorf("invoice.Total() = %d, want %d", total, tt.wantTotal)
			}
		})
	}
}

func TestEmptyInvoiceIsRejected(t *testing.T) {
	_, err := invoice.Total(nil)

	if !errors.Is(err, invoice.ErrEmptyInvoice) {
		t.Errorf("invoice.Total(nil) error = %v, want ErrEmptyInvoice", err)
	}
}
```
