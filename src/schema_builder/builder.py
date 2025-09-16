class SchemaBuilder:
    def __init__(self, dialect="sqlite"):
        self.dialect = dialect
        self.schema_path = None

    def from_file(self, schema_path):
        # Save schema path for now (real parsing can come later)
        self.schema_path = schema_path
        return self

    def to_sql(self):
        # Temporary output for testing
        return f"-- SQL CREATE TABLE statement for {self.schema_path} using dialect {self.dialect}"


