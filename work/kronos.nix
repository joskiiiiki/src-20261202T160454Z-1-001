{
  lib,
  python,
  buildPythonPackage,
  fetchFromGitHub,
  einops,
  huggingface-hub,
  numpy,
  pandas,
  safetensors,
  torch,
  tqdm,
}:

buildPythonPackage {
  pname = "kronos";
  # No tags/releases upstream; pin to the latest master commit.
  version = "0-unstable-2026-04-13";
  pyproject = false;
  dontBuild = true;

  src = fetchFromGitHub {
    owner = "shiyu-coder";
    repo = "Kronos";
    rev = "67b630e67f6a18c9e9be918d9b4337c960db1e9a";
    hash = "sha256-Thaq1b4JdSSTAWvwIu4i3DzroeUr0DP+gMLn1tPwDIc=";
  };

  # Upstream ships the model code as a bare `model/` directory meant to be
  # used from a checkout (`from model import ...`), not an installable
  # package. Repackage it as `kronos` and fix up the one absolute
  # intra-package import that assumed the `model` name.
  postPatch = ''
    substituteInPlace model/kronos.py \
      --replace-fail "from model.module import *" "from .module import *"
  '';

  installPhase = ''
    runHook preInstall
    dest=$out/${python.sitePackages}/kronos
    mkdir -p "$dest"
    cp model/*.py "$dest"/
    runHook postInstall
  '';

  dependencies = [
    einops
    huggingface-hub
    numpy
    pandas
    safetensors
    torch
    tqdm
  ];

  pythonImportsCheck = [ "kronos" ];

  meta = {
    description = "Foundation model for the language of financial markets (K-line forecasting)";
    homepage = "https://github.com/shiyu-coder/Kronos";
    license = lib.licenses.mit;
  };
}
