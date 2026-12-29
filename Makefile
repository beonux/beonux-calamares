.PHONY: check test install verify-install

export PYTHONDONTWRITEBYTECODE := 1
export PYTHONPYCACHEPREFIX := /tmp/beonux-calamares-pycache
DESTDIR ?=

check:
	@python3 scripts/check-diagrams.py
	@python3 scripts/check-readme.py
	@python3 scripts/check-name.py
	@python3 scripts/check_names.py
	@python3 scripts/check-calamares.py
	@bash -n scripts/beonux-calamares-hwdetect.sh
	@bash -n scripts/beonux-calamares-finalize.sh
	@bash -n usr/bin/beonux-calamares-launch
	@bash -n PKGBUILD
	@python3 -m py_compile scripts/check-calamares.py scripts/check-readme.py
	@echo "[check] beonux-calamares checks passed."

test: check
	@python3 -m unittest discover -s tests -v
	@$(MAKE) verify-install
	@echo "[test] beonux-calamares tests passed."

install:
	@install -dm0755 "$(DESTDIR)/etc/calamares/modules"
	@install -dm0755 "$(DESTDIR)/usr/share/calamares/branding/beonux"
	@install -dm0755 "$(DESTDIR)/usr/libexec/beonux-calamares"
	@install -dm0755 "$(DESTDIR)/usr/bin"
	@install -dm0755 "$(DESTDIR)/usr/share/applications"
	@cp -a etc/calamares/. "$(DESTDIR)/etc/calamares/"
	@cp -a branding/beonux/. "$(DESTDIR)/usr/share/calamares/branding/beonux/"
	@install -Dm0755 scripts/beonux-calamares-hwdetect.sh "$(DESTDIR)/usr/libexec/beonux-calamares/beonux-calamares-hwdetect.sh"
	@install -Dm0755 scripts/beonux-calamares-finalize.sh "$(DESTDIR)/usr/libexec/beonux-calamares/beonux-calamares-finalize.sh"
	@install -Dm0755 usr/bin/beonux-calamares-launch "$(DESTDIR)/usr/bin/beonux-calamares-launch"
	@install -Dm0644 usr/share/applications/beonux-calamares.desktop "$(DESTDIR)/usr/share/applications/beonux-calamares.desktop"

verify-install:
	@stage="$$(mktemp -d)" && trap 'rm -rf "$$stage"' EXIT && \
		$(MAKE) install DESTDIR="$$stage" >/dev/null && \
		test -f "$$stage/etc/calamares/settings.conf" && \
		test -f "$$stage/etc/calamares/modules/mount.conf" && \
		test -f "$$stage/usr/share/calamares/branding/beonux/branding.desc" && \
		test -f "$$stage/usr/share/calamares/branding/beonux/show.qml" && \
		test -f "$$stage/usr/share/calamares/branding/beonux/logo.svg" && \
		test -x "$$stage/usr/libexec/beonux-calamares/beonux-calamares-hwdetect.sh" && \
		test -x "$$stage/usr/bin/beonux-calamares-launch" && \
		echo "[verify-install] Staged Calamares installation verified."

.PHONY: bench
bench:
	@bash scripts/bench.sh

.PHONY: coverage
coverage:
	@python3 scripts/coverage.py

.PHONY: lean
lean:
	@PATH="$$HOME/.elan/bin:$$PATH" bash -c 'cd proofs && lake build'

.PHONY: telemetry
telemetry:
	@python3 scripts/observability.py

.PHONY: sbom
sbom:
	@python3 scripts/sbom.py --verify
