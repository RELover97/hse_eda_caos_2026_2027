# Every src/program_*.c is an independent demonstration or CLI program.
# All src/module_*.c files are linked into programs and C unit tests.
CC ?= cc
BUILD ?= build
CPPFLAGS ?= -Iinclude
CFLAGS ?= -std=c11 -O2 -g -Wall -Wextra -Wpedantic -Werror
LDFLAGS ?=

PROGRAM_SOURCES := $(wildcard src/program_*.c)
PROGRAM_BINS := $(patsubst src/program_%.c,$(BUILD)/%,$(PROGRAM_SOURCES))
MODULE_SOURCES := $(wildcard src/module_*.c)
MODULE_HEADERS := $(wildcard include/*.h)
UNIT_SOURCE := $(wildcard tests/test_functions.c)
UNIT_BIN := $(if $(UNIT_SOURCE),$(BUILD)/test_functions)

.PHONY: all test stages test-char-modes test-ubsan clean
all: $(PROGRAM_BINS)

$(BUILD):
	mkdir -p "$@"

$(BUILD)/%: src/program_%.c $(MODULE_SOURCES) $(MODULE_HEADERS) | $(BUILD)
	$(CC) $(CPPFLAGS) $(CFLAGS) $< $(MODULE_SOURCES) $(LDFLAGS) -o "$@"

$(BUILD)/test_functions: tests/test_functions.c $(MODULE_SOURCES) $(MODULE_HEADERS) | $(BUILD)
	$(CC) $(CPPFLAGS) $(CFLAGS) $< $(MODULE_SOURCES) $(LDFLAGS) -o "$@"

test: all $(UNIT_BIN)
	@if [ -n "$(UNIT_BIN)" ]; then "$(UNIT_BIN)"; fi
	SEMINAR_BUILD="$(BUILD)" python3 -m unittest discover -s tests -p 'test_*.py' -v

# All four phases are visible as concrete files:
# .i preprocessed C, .s assembly, .o relocatable object, final binary.
stages: | $(BUILD)
	mkdir -p "$(BUILD)/stages"
	$(CC) $(CPPFLAGS) $(CFLAGS) -E src/program_machine.c -o "$(BUILD)/stages/machine.i"
	$(CC) $(CPPFLAGS) $(CFLAGS) -S src/program_machine.c -o "$(BUILD)/stages/machine.s"
	$(CC) $(CPPFLAGS) $(CFLAGS) -c src/program_machine.c -o "$(BUILD)/stages/machine.o"
	$(CC) $(CPPFLAGS) $(CFLAGS) "$(BUILD)/stages/machine.o" $(LDFLAGS) -o "$(BUILD)/stages/machine"

# Signedness of plain char is implementation-defined, but comparisons in
# our functions use unsigned char and must give identical results in both.
test-char-modes:
	$(MAKE) BUILD=build/signed CFLAGS="$(CFLAGS) -fsigned-char" test
	$(MAKE) BUILD=build/unsigned CFLAGS="$(CFLAGS) -funsigned-char" test

# UndefinedBehaviorSanitizer: targets compile with instrumentation.
test-ubsan:
	$(MAKE) BUILD=build/ubsan CFLAGS="$(CFLAGS) -fsanitize=undefined -fno-sanitize-recover=undefined" LDFLAGS="$(LDFLAGS) -fsanitize=undefined" test

clean:
	rm -rf build
