// Package settings reads the configuration file of the service.
package settings

import (
	"encoding/json"
	"fmt"
	"io"
	"time"
)

const defaultTimeoutSeconds = 30

// Settings holds the values the service needs to start.
type Settings struct {
	Address        string `json:"address"`
	TimeoutSeconds int    `json:"timeout_seconds"`
}

// Read decodes the settings and fills in the defaults.
func Read(r io.Reader) (Settings, error) {
	s := Settings{TimeoutSeconds: defaultTimeoutSeconds}

	dec := json.NewDecoder(r)
	// Without this, a typo in a key is ignored and the default is used silently.
	dec.DisallowUnknownFields()
	if err := dec.Decode(&s); err != nil {
		return Settings{}, fmt.Errorf("decode settings: %w", err)
	}

	if err := s.validate(); err != nil {
		return Settings{}, fmt.Errorf("validate settings: %w", err)
	}
	return s, nil
}

// Timeout returns the timeout as a duration.
func (s Settings) Timeout() time.Duration {
	return time.Duration(s.TimeoutSeconds) * time.Second
}

func (s Settings) validate() error {
	if s.Address == "" {
		return fmt.Errorf("address is required")
	}
	if s.TimeoutSeconds <= 0 {
		return fmt.Errorf("timeout_seconds must be positive, got %d", s.TimeoutSeconds)
	}
	return nil
}
