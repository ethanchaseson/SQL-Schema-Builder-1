import argparse
from schema_builder.builder import SchemaBuilder

def main():
    parser = argparse.ArgumentParser(description="Convert JSON/YAML schema into SQL CREATE TABLE statements.")
    parser.add_argument("schema", help="Path to schema file (JSON or YAML)")
    parser.add_argument("--dialect", default="sqlite", help="SQL dialect (sqlite, postgres, mysql)")
    args = parser.parse_args()

    sql = SchemaBuilder(dialect=args.dialect).from_file(args.schema).to_sql()
    print(sql)

if __name__ == "__main__":
    main()


