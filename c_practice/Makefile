CC ?= cc
CFLAGS ?= -std=c17 -O2 -g -Wall -Wextra -Wpedantic -Werror
LDFLAGS ?=
SOURCES := $(wildcard src/*.c demos/*.c)
PROGRAMS := $(addprefix build/,$(notdir $(SOURCES:.c=)))
.PHONY: all check sanitize clean
all: $(PROGRAMS)
build:
	mkdir -p $@
build/%: src/%.c | build
	$(CC) $(CFLAGS) $< $(LDFLAGS) -o $@
build/%: demos/%.c | build
	$(CC) $(CFLAGS) $< $(LDFLAGS) -o $@
check: all
	python3 tests/check.py
sanitize:
	$(MAKE) clean
	$(MAKE) check CFLAGS='-std=c17 -O1 -g -Wall -Wextra -Wpedantic -Werror -fsanitize=address,undefined -fno-omit-frame-pointer' LDFLAGS='-fsanitize=address,undefined'
clean:
	rm -rf build
