{
  description = "Qwen3-TTS development environment";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs =
    {
      self,
      nixpkgs,
      flake-utils,
    }:
    flake-utils.lib.eachDefaultSystem (
      system:
      let
        pkgs = import nixpkgs {
          inherit system;
          config.allowUnfree = true;
          config.cudaSupport = true;
        };
      in
      {
        devShells.default = pkgs.mkShell {
          buildInputs =
            with pkgs;
            [
              # Version control
              git

              # Python environment manager
              uv

              # Direnv for automatic environment activation
              direnv

              # Python (uv will manage packages)
              python312

              # System dependencies for audio processing
              libsndfile
              ffmpeg

              # CUDA support (if available on system)
            ]
            ++ pkgs.lib.optionals pkgs.stdenv.isLinux [
              cudaPackages.cudatoolkit
              cudaPackages.cudnn
            ];

          shellHook = ''
            echo "Qwen3-TTS development environment"
            echo ""
            echo "Setup instructions:"
            echo "  1. Run: uv sync"
            echo "  2. Run: uv run python example.py"
            echo ""

            # Set up library paths for audio
            export LD_LIBRARY_PATH="${
              pkgs.lib.makeLibraryPath [
                pkgs.libsndfile
              ]
            }:$LD_LIBRARY_PATH"
          '';
        };
      }
    );
}
