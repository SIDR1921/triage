all: test

test:
	python3 -m pytest

killswitch:
	mkdir -p state
	touch state/KILL

resume:
	rm -f state/KILL

clean:
	rm -rf reports/raw/* reports/final/* state/KILL