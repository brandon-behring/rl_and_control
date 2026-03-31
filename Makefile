# RL and Control Theory — Root Makefile
# Convenience targets for testing and guide building.

.PHONY: test guide check clean

# Run all Python tests
test:
	.venv/bin/python -m pytest experiments/python/ experiments/jax/ -v

# Build guide (fast single-pass)
guide:
	$(MAKE) -C guides pilot

# Run tests + check guide build
check: test
	$(MAKE) -C guides check

# Clean build artifacts
clean:
	$(MAKE) -C guides clean
