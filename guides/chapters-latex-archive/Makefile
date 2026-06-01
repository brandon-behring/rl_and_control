# RL and Control Theory Guide
# Build with: make all (full), make pilot (fast single-pass)

MAIN = main
OUTDIR = output

.PHONY: all pilot check clean

# Full build: multiple lualatex + biber passes via latexmk
all:
	latexmk -r .latexmkrc $(MAIN).tex

# Fast single-pass for iteration (no bibliography resolution)
pilot:
	mkdir -p $(OUTDIR)
	lualatex -shell-escape -interaction=nonstopmode -file-line-error \
		-output-directory=$(OUTDIR) $(MAIN).tex

# Check build log for errors and warnings
check:
	@if [ ! -f $(OUTDIR)/$(MAIN).log ]; then \
		echo "ERROR: No build log found. Run 'make all' or 'make pilot' first."; \
		exit 1; \
	fi
	@echo "=== Errors ==="
	@ERRORS=$$(grep -c "^!" $(OUTDIR)/$(MAIN).log 2>/dev/null || echo 0); \
		echo "$$ERRORS errors"; \
		if [ "$$ERRORS" -gt 0 ]; then exit 1; fi
	@echo "=== Warnings ==="
	@grep -ci "warning" $(OUTDIR)/$(MAIN).log 2>/dev/null || echo "0 warnings"
	@echo "=== Undefined references ==="
	@grep -c "undefined" $(OUTDIR)/$(MAIN).log 2>/dev/null || echo "0 undefined"

# Remove all build artifacts
clean:
	rm -rf $(OUTDIR)/*.aux $(OUTDIR)/*.bbl $(OUTDIR)/*.bcf $(OUTDIR)/*.blg
	rm -rf $(OUTDIR)/*.fdb_latexmk $(OUTDIR)/*.fls $(OUTDIR)/*.idx
	rm -rf $(OUTDIR)/*.ilg $(OUTDIR)/*.ind $(OUTDIR)/*.lof $(OUTDIR)/*.lot
	rm -rf $(OUTDIR)/*.out $(OUTDIR)/*.run.xml $(OUTDIR)/*.synctex.gz
	rm -rf $(OUTDIR)/*.toc $(OUTDIR)/*.pygtex $(OUTDIR)/*.pygstyle
	rm -rf $(OUTDIR)/*.log
	rm -rf _minted-*
