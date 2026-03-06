export AIDER_DOCKER=1
export AIDER_BENCHMARK_DIR=/workdir/aider/tmp.benchmarks

export OPENAI_API_BASE=http://localhost:8000/v1
export OPENAI_API_KEY=dummy

./benchmark.py kimi-k2.5-rust-run \
    --model openai/moonshotai/Kimi-K2.5/ \
    --edit-format whole \
    --languages rust \
    --threads 4 \
    --exercises-dir polyglot-benchmark \
    --num-tests 1 \
    --custom-prompt \