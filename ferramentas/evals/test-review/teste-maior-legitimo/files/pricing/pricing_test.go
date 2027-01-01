package pricing_test

import (
	"testing"

	"example.com/store/pricing"
)

func TestItemsPrice(t *testing.T) {
	tests := []struct {
		name string
		cart pricing.Cart
		want int64
	}{
		{"empty cart", nil, 0},
		{"one item", pricing.Cart{{Quantity: 1, PriceCents: 1000}}, 1000},
		{"several items with quantities", pricing.Cart{
			{Quantity: 2, PriceCents: 1000},
			{Quantity: 3, PriceCents: 150},
		}, 2450},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := pricing.ItemsPrice(tt.cart); got != tt.want {
				t.Errorf("ItemsPrice() = %d, want %d", got, tt.want)
			}
		})
	}
}

func TestDelivery_DependsOnNumberOfUnits(t *testing.T) {
	tests := []struct {
		name string
		cart pricing.Cart
		want int64
	}{
		{"empty cart", nil, 0},
		{"1 unit", pricing.Cart{{Quantity: 1}}, 500},
		{"3 units", pricing.Cart{{Quantity: 3}}, 500},
		{"4 units in two items", pricing.Cart{{Quantity: 1}, {Quantity: 3}}, 1250},
		{"10 units", pricing.Cart{{Quantity: 10}}, 1250},
		{"11 units", pricing.Cart{{Quantity: 11}}, 2000},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := pricing.Delivery(tt.cart); got != tt.want {
				t.Errorf("Delivery() = %d, want %d", got, tt.want)
			}
		})
	}
}

func TestElectronicsSurcharge_ChargedOnce(t *testing.T) {
	tests := []struct {
		name string
		cart pricing.Cart
		want int64
	}{
		{"empty cart", nil, 0},
		{"no electronics", pricing.Cart{{Quantity: 1}}, 0},
		{"one electronic after another item", pricing.Cart{{Quantity: 1}, {Electronic: true, Quantity: 1}}, 750},
		{"two electronics", pricing.Cart{{Electronic: true, Quantity: 1}, {Electronic: true, Quantity: 2}}, 750},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := pricing.ElectronicsSurcharge(tt.cart); got != tt.want {
				t.Errorf("ElectronicsSurcharge() = %d, want %d", got, tt.want)
			}
		})
	}
}

func TestFinalPrice_SumsTheRules(t *testing.T) {
	fixed := func(cents int64) pricing.Rule {
		return func(pricing.Cart) int64 { return cents }
	}
	calculator := pricing.NewCalculatorWith(fixed(100), fixed(0), fixed(200))

	if got := calculator.FinalPrice(nil); got != 300 {
		t.Errorf("FinalPrice() = %d, want 300", got)
	}
}

func TestNewCalculator_AppliesAllRules(t *testing.T) {
	cart := pricing.Cart{
		{Electronic: true, Quantity: 1, PriceCents: 29900},
		{Quantity: 2, PriceCents: 1200},
		{Quantity: 3, PriceCents: 150},
	}

	got := pricing.NewCalculator().FinalPrice(cart)

	// items 32750 + delivery of 6 units 1250 + electronics 750
	if want := int64(34750); got != want {
		t.Errorf("FinalPrice() = %d, want %d", got, want)
	}
}
