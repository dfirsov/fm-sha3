#!/usr/bin/env bash
# Regenerate the upstream SymCRust verification target in a dedicated checkout.
set -euo pipefail

here=$(cd "$(dirname "$0")" && pwd)
work=${1:-"$here/../.lake/extract-437"}
mkdir -p "$work"
work=$(cd "$work" && pwd)
aeneas="$work/aeneas"
charon="$aeneas/charon"
symcrypt="$work/SymCrypt"
rust="$symcrypt/SymCRust"
export OPAMROOT=${EXTRACT_OPAMROOT:-"$work/opam"}
export RUSTUP_HOME=${EXTRACT_RUSTUP_HOME:-"$work/rustup"}
export OPAMJOBS=${OPAMJOBS:-6}
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-6}
export LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-5}
unset OPAMSWITCH OPAM_SWITCH_PREFIX OCAMLPATH CAML_LD_LIBRARY_PATH OCAML_TOPLEVEL_PATH

checkout() {
    local path=$1 url=$2 revision=$3
    if [[ ! -e "$path" ]]; then
        git init -q "$path"
        git -C "$path" remote add origin "$url"
        git -C "$path" fetch --quiet --depth=1 origin "$revision"
        git -C "$path" checkout --quiet --detach FETCH_HEAD
    fi
    if [[ $(git -C "$path" rev-parse HEAD) != "$revision" ]]; then
        echo "Unexpected revision in $path. Use a fresh workspace." >&2
        exit 1
    fi
}

checkout "$symcrypt" https://github.com/microsoft/SymCrypt.git c2e575ace0ea4b6b7a4184c1f19b81d1d5b2b5be
checkout "$aeneas" https://github.com/AeneasVerif/aeneas.git 5a1b6eb7abc81e3ec82724c23a4b027d5b7c0a91
checkout "$charon" https://github.com/AeneasVerif/charon.git "$(tail -1 "$aeneas/charon-pin")"
git -C "$charon" submodule update --init --recursive
git -C "$rust" diff --exit-code HEAD -- src Cargo.toml Cargo.lock build.rs .cargo Makefile scripts

# Use Charon's rustc and the three Linux targets in SymCRust's Makefile.
export RUSTUP_TOOLCHAIN=$(awk -F'"' '/^channel/{print $2}' "$charon/rust-toolchain")
rustup toolchain install "$RUSTUP_TOOLCHAIN" --profile minimal --no-self-update \
    --component rustc-dev,rust-src,llvm-tools \
    --target x86_64-unknown-linux-gnu,aarch64-unknown-linux-gnu,i686-unknown-linux-gnu
(cd "$charon/charon" && cargo build --locked --bins)
mkdir -p "$charon/bin" "$aeneas/bin"
cp "$charon/charon/target/debug/"{charon,charon-driver} "$charon/bin/"

if [[ ! -f "$OPAMROOT/config" ]]; then
    opam init --bare --no-setup -y default https://opam.ocaml.org
fi
if [[ ! -d "$OPAMROOT/build/.opam-switch" ]]; then
    opam switch create build ocaml-base-compiler.5.3.0 -y
fi
export OPAMSWITCH=build
make -C "$charon" charon-ml/src/CharonVersion.ml
(cd "$aeneas" && opam install -y --deps-only ./src ./charon)
(cd "$aeneas/src" && opam exec -- dune build -j "$OPAMJOBS" main.exe)
install -m 755 "$aeneas/src/_build/default/main.exe" "$aeneas/bin/aeneas"

# The patch only changes the handwritten models imported by the generated code.
if ! git -C "$symcrypt" apply --reverse --check "$here/lean437.patch" 2>/dev/null; then
    git -C "$symcrypt" apply "$here/lean437.patch"
fi
cp "$aeneas/backends/lean/lean-toolchain" "$rust/lean/lean-toolchain"
cmp "$here/../../lean-toolchain" "$rust/lean/lean-toolchain"
make -C "$rust" extract AENEAS_HOME="$aeneas" CHARON_HOME="$charon" \
    AENEAS_OPTIONS="-use-lean-modules false"

cd "$rust/lean"
(cd Symcrust/Code && sha256sum --check "$here/generated.sha256")
export MATHLIB_NO_CACHE_ON_UPDATE=1
lake update
lake exe cache get Symcrust/Code/Funs.lean
lake --log-level=error build Symcrust.Code.Funs
lake env lean "$here/CheckExtraction.lean"
echo "Verified extracted definitions in $rust/lean/Symcrust/Code"
