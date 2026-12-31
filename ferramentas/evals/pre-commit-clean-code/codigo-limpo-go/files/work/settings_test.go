package settings

import (
	"strings"
	"testing"
	"time"
)

func TestRead(t *testing.T) {
	tests := []struct {
		name        string
		input       string
		wantTimeout time.Duration
		wantErr     bool
	}{
		{"uses the default timeout", `{"address": ":80"}`, 30 * time.Second, false},
		{"uses the given timeout", `{"address": ":80", "timeout_seconds": 5}`, 5 * time.Second, false},
		{"refuses a missing address", `{}`, 0, true},
		{"refuses a zero timeout", `{"address": ":80", "timeout_seconds": 0}`, 0, true},
		{"refuses an unknown key", `{"address": ":80", "timeout": 5}`, 0, true},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got, err := Read(strings.NewReader(tt.input))

			if (err != nil) != tt.wantErr {
				t.Fatalf("error = %v, wantErr %v", err, tt.wantErr)
			}
			if got.Timeout() != tt.wantTimeout {
				t.Errorf("timeout = %v, want %v", got.Timeout(), tt.wantTimeout)
			}
		})
	}
}
