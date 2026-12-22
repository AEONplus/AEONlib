# Run offline unit tests
test:
    pytest

# Run tests that communicate with observatory services
test-online: test
    pytest -m online

# Same as test-online but tries to guarantee no data is modified
test-no-side-effect: test
    pytest -m online -m "not side_effect"

# Update LCO generated instrument file
update-lco:
    curl https://observe.lco.global/api/instruments/ | codegen/lco/generator.py LCO > src/aeonlib/ocs/lco/instruments.py

# Update SOAR generated instrument file
update-soar:
    curl https://observe.lco.global/api/instruments/ | codegen/lco/generator.py SOAR > src/aeonlib/ocs/soar/instruments.py

# Update Blanco generated instrument file
update-blanco:
    curl https://observe.lco.global/api/instruments/ | codegen/lco/generator.py BLANCO > src/aeonlib/ocs/blanco/instruments.py

# Update SAAO generated instrument file
update-saao:
    curl https://ocsio.saao.ac.za/api/instruments/ | codegen/lco/generator.py SAAO > src/aeonlib/ocs/saao/instruments.py

# Update the CFHT generated models via swagger
update-cfht:
    codegen/cfht/generator.py > src/aeonlib/cfht/models.py

# Update all generated instrument files
update-all: update-lco update-saao update-blanco update-cfht
    @echo "All updates completed"

type-check:
    uvx ty check .

bump-deps:
    uv sync -U --extra lt --extra eso --extra salt --extra gemini --group codegen --group dev

docs:
    uv run --all-extras --group docs sphinx-build -b html -d build/docs/doctrees docs build/docs/sphinx

docs-serve: docs
    python -m http.server 8000 --directory build/docs/sphinx
