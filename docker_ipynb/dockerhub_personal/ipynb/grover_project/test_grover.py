from grover import run_grover


def test_grover_finds_target():
    counts, iterations = run_grover("101", shots=1000)
    winner = max(counts, key=counts.get)
    assert iterations == 2
    assert winner == "101"
    assert counts["101"] > 800


if __name__ == "__main__":
    test_grover_finds_target()
    print("OK: Grover trova lo stato 101")
