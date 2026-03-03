{
  description = "Basic python flake";

  inputs = { flake-utils.url = "github:numtide/flake-utils"; };

  outputs = { self, flake-utils, nixpkgs }:
    flake-utils.lib.eachDefaultSystem (system:
      let pkgs = import nixpkgs {
            inherit system;
            config.allowUnfree = true;
          };
          python = pkgs.python3.withPackages (pypkgs: [
            pypkgs.numpy
            pypkgs.pandas
          ]);
      in {
        packages = { };
        devShell = pkgs.mkShell {
          inputsFrom = [ ];
          buildInputs = [ python pkgs.bashInteractive pkgs.github-copilot-cli ];
        };
      });
}
