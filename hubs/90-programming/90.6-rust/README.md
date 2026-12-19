# Rust from the command line

Compile a single file with rustc, then run a crate with Cargo. Use stable Rust. The guessing game needs access to the crate registry on its first build.

```sh
rustc study/hello_world/main.rs -o hello
./hello
cargo run --manifest-path study/hello_cargo/Cargo.toml
cargo run --manifest-path study/guessing/Cargo.toml
```

## Learning path

- [Variables](study/intro_variable/main.rs), [types](study/types/) and [collections](study/strings_tuplas_arrays_slices/)
- [Functions](study/intro_fn/), [loops](study/intro_loop/) and [accumulation](study/intro_loop_add/)
- [Calculator](study/calculator/) and [guessing game](study/guessing/)

Read the [Cargo notes in Portuguese](Cargo.md). Compare the bare Rust file with a crate and identify where the latter declares its dependencies.

Adapted from `rust-intro` at `fb5e4fb`. See [LICENSE](LICENSE).
