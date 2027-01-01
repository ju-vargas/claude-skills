package installments_test

import (
	"errors"
	"slices"
	"testing"

	"example.com/store/installments"
)

func TestSplit(t *testing.T) {
	tests := []struct {
		name  string
		total int64
		count int
		want  []int64
	}{
		{"single installment is the whole total", 5000, 1, []int64{5000}},
		{"three installments", 9000, 3, []int64{3000, 3000, 3000}},
		{"maximum of twelve installments", 1200, 12,
			[]int64{100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100}},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got, err := installments.Split(tt.total, tt.count)
			if err != nil {
				t.Fatalf("Split(%d, %d) error = %v", tt.total, tt.count, err)
			}
			if !slices.Equal(got, tt.want) {
				t.Errorf("Split(%d, %d) = %v, want %v", tt.total, tt.count, got, tt.want)
			}
		})
	}
}

func TestSplit_RejectsInvalidCount(t *testing.T) {
	for _, count := range []int{0, 13} {
		if _, err := installments.Split(1200, count); !errors.Is(err, installments.ErrInvalidCount) {
			t.Errorf("Split(1200, %d) error = %v, want ErrInvalidCount", count, err)
		}
	}
}
