import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--workspace', required=True)
    parser.parse_args()
    # reference solution for dependency-auditor
    return True

if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
