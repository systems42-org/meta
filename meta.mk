# Meta-repository targets: create, sync and harvest project wikis. Included by
# the Makefile; new-project.sh does not ship this file, so project wikis have
# none of these targets. They wrap _system/scripts/new-project.sh; see that
# file's header and the sys42-new-project skill.

.PHONY: new sync harvest migrate-decisions migrate-requirements migrate-domain-terms

help::
	@echo "make new TARGET=../foo NAME=\"Foo Shop\" [TAGLINE=\"...\"]"
	@echo "              create a fresh wiki beside this one: method files, no content"
	@echo "make sync TARGET=../foo [FORCE=1]"
	@echo "              refresh the method files in a wiki created with 'make new'"
	@echo "              (refuses uncommitted changes to them there; FORCE=1 overwrites)"
	@echo "make harvest TARGET=../foo [OUT=file.patch]"
	@echo "              bring method changes made in that wiki back here as a patch to review"
	@echo "make migrate-decisions TARGET=../foo"
	@echo "              move an older wiki's _system/adr/ into wiki/decisions/ (needed before sync)"
	@echo "make migrate-requirements TARGET=../foo"
	@echo "              give an older wiki's FRs and use cases notation + level (needed before sync)"
	@echo "make migrate-domain-terms TARGET=../foo"
	@echo "              move glossary and data-model pages into wiki/domain-terms/ before sync"

# TARGET is a directory, NAME the system whose requirements the new wiki holds.
new:
	@test -n "$(TARGET)" || { echo "usage: make new TARGET=<dir> NAME=\"<System>\" [TAGLINE=\"<line>\"] [LANGUAGE=<code>]"; exit 2; }
	@test -n "$(NAME)"   || { echo "usage: make new TARGET=<dir> NAME=\"<System>\" [TAGLINE=\"<line>\"] [LANGUAGE=<code>]"; exit 2; }
	./_system/scripts/new-project.sh new "$(TARGET)" --name "$(NAME)" --tagline "$(TAGLINE)" --language "$(or $(LANGUAGE),en)"

sync:
	@test -n "$(TARGET)" || { echo "usage: make sync TARGET=<dir> [FORCE=1]"; exit 2; }
	./_system/scripts/new-project.sh sync "$(TARGET)" $(if $(FORCE),--force,)

harvest:
	@test -n "$(TARGET)" || { echo "usage: make harvest TARGET=<dir> [OUT=<patch-file>]"; exit 2; }
	./_system/scripts/new-project.sh harvest "$(TARGET)" $(if $(OUT),--out "$(OUT)",)

migrate-decisions:
	@test -n "$(TARGET)" || { echo "usage: make migrate-decisions TARGET=<dir>"; exit 2; }
	./_system/scripts/new-project.sh migrate-decisions "$(TARGET)"

migrate-requirements:
	@test -n "$(TARGET)" || { echo "usage: make migrate-requirements TARGET=<dir>"; exit 2; }
	./_system/scripts/new-project.sh migrate-requirements "$(TARGET)"

migrate-domain-terms:
	@test -n "$(TARGET)" || { echo "usage: make migrate-domain-terms TARGET=<dir>"; exit 2; }
	./_system/scripts/new-project.sh migrate-domain-terms "$(TARGET)"
