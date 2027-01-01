package pricing

type Item struct {
	Electronic bool
	Quantity   int
	PriceCents int64
}

type Cart []Item

// Rule computes one component of the final price, in cents.
type Rule func(Cart) int64

type Calculator struct {
	rules []Rule
}

func NewCalculatorWith(rules ...Rule) Calculator {
	return Calculator{rules: rules}
}

// NewCalculator returns the calculator used in production.
func NewCalculator() Calculator {
	return NewCalculatorWith(ItemsPrice, Delivery, ElectronicsSurcharge)
}

func (c Calculator) FinalPrice(cart Cart) int64 {
	var total int64
	for _, rule := range c.rules {
		total += rule(cart)
	}
	return total
}

func ItemsPrice(cart Cart) int64 {
	var total int64
	for _, item := range cart {
		total += int64(item.Quantity) * item.PriceCents
	}
	return total
}

func Delivery(cart Cart) int64 {
	units := 0
	for _, item := range cart {
		units += item.Quantity
	}
	switch {
	case units == 0:
		return 0
	case units <= 3:
		return 500
	case units <= 10:
		return 1250
	default:
		return 2000
	}
}

func ElectronicsSurcharge(cart Cart) int64 {
	for _, item := range cart {
		if item.Electronic {
			return 750
		}
	}
	return 0
}
