package installments

import "errors"

var ErrInvalidCount = errors.New("installments: count must be between 1 and 12")

// Split returns the amount, in cents, of each installment.
func Split(totalCents int64, count int) ([]int64, error) {
	if count < 1 || count > 12 {
		return nil, ErrInvalidCount
	}
	parts := make([]int64, count)
	for i := range parts {
		parts[i] = totalCents / int64(count)
	}
	return parts, nil
}
