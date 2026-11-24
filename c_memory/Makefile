CC ?= gcc
CFLAGS ?= -std=c17 -O2 -g -Wall -Wextra -Wpedantic -Werror
LDFLAGS ?=
# Каждый каталог задачи — отдельная программа, все его .c компилируются вместе.
TASKS := $(sort $(wildcard tasks/[0-9][0-9]_*))
NAMES := $(notdir $(TASKS))
BINS := $(addprefix build/,$(NAMES))
.PHONY: all check clean sanitize

all: $(BINS)
.SECONDEXPANSION:
build/%: $$(wildcard tasks/$$*/*.c) $$(wildcard tasks/$$*/*.h) | build
	$(CC) $(CFLAGS) $(filter %.c,$^) $(LDFLAGS) -o $@

build:
	mkdir -p $@

check: all
	@set -e; for program in $(BINS); do echo "--- $$program ---"; "$$program"; done

sanitize:
	$(MAKE) clean
	$(MAKE) CC="$(CC)" CFLAGS="-std=c17 -O1 -g -Wall -Wextra -Wpedantic -Werror -fsanitize=address,undefined -fno-omit-frame-pointer" LDFLAGS="-fsanitize=address,undefined" check
clean:
	rm -rf build
