"""Customer 360 knowledge graph: validate the data, then ask it questions.

Run:  python run.py
      python run.py --strict      (exit with code 1 if validation fails)

Steps:
  1. Load the ontology (vocabulary) and the data (customers) into one graph.
  2. Validate the data against the SHACL shapes (data-quality rules).
  3. Run every SPARQL query in queries/ and print the results as tables.
"""

import argparse
import sys
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Namespace, URIRef

HERE = Path(__file__).parent
SH = Namespace("http://www.w3.org/ns/shacl#")


def load(name: str) -> Graph:
    g = Graph()
    g.parse(HERE / name, format="turtle")
    return g


def short(term: object, graph: Graph) -> str:
    """Show ex:marcus-email instead of the full URL. Plain values stay as they are."""
    if isinstance(term, URIRef):
        return graph.namespace_manager.normalizeUri(term)
    return str(term)


def print_table(headers: list[str], rows: list[list[str]]) -> None:
    widths = [max(len(h), *(len(r[i]) for r in rows)) if rows else len(h) for i, h in enumerate(headers)]
    line = "  ".join(h.ljust(w) for h, w in zip(headers, widths))
    print(line)
    print("  ".join("-" * w for w in widths))
    for r in rows:
        print("  ".join(c.ljust(w) for c, w in zip(r, widths)))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--data", default="data.ttl", help="data file to check (default: data.ttl)")
    parser.add_argument("--strict", action="store_true", help="exit with code 1 if validation fails")
    args = parser.parse_args()

    # Step 1. Load.
    ontology = load("ontology.ttl")
    data = load(args.data)
    shapes = load("shapes.ttl")
    print(f"Loaded {len(ontology)} ontology triples and {len(data)} data triples.\n")

    # Step 2. Validate. ont_graph lets SHACL see that an EmailContactPoint
    # is a ContactPoint, so the contact point rules apply to emails too.
    conforms, report, _ = validate(data, shacl_graph=shapes, ont_graph=ontology, inference="none")
    print("=" * 70)
    print("VALIDATION (SHACL)")
    print("=" * 70)
    if conforms:
        print("Conforms: every rule passed.\n")
    else:
        results = list(report.subjects(predicate=None, object=SH.ValidationResult))
        print(f"Conforms: NO. {len(results)} problem(s) found:\n")
        for r in results:
            focus = short(report.value(r, SH.focusNode), data)
            message = report.value(r, SH.resultMessage)
            print(f"  - {focus}: {message}")
        print()

    # Step 3. Query. The queries run on ontology + data together, so they can
    # use class labels (e.g. "Email") defined in the ontology.
    graph = ontology + data
    for query_file in sorted((HERE / "queries").glob("*.rq")):
        text = query_file.read_text()
        title = next((ln[2:] for ln in text.splitlines() if ln.startswith("# ")), query_file.name)
        print("=" * 70)
        print(title.upper())
        print("=" * 70)
        result = graph.query(text)
        headers = [str(v) for v in result.vars]
        rows = [[short(c, graph) if c is not None else "" for c in row] for row in result]
        print_table(headers, rows)
        print()

    return 1 if (args.strict and not conforms) else 0


if __name__ == "__main__":
    sys.exit(main())
