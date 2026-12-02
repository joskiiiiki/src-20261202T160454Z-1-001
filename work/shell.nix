{ pkgs ? import <nixpkgs> { config.allowUnfree = true; } }:
let
  py = pkgs.python313;
  kronos = py.pkgs.callPackage ./kronos.nix { };
in
pkgs.mkShell {
  packages = [
    (py.withPackages (p: with p; [ pandas pyarrow numpy scipy scikit-learn matplotlib torch kronos attrs rich tqdm ]))
  ];
}
