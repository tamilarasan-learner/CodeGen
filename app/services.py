from typing import List

import pandas as pd


def generate_code():
    df = pd.read_excel(r"C:\Users\Tamilarasan & Others\Desktop\Python E-commerce.xlsx")
    # print(df["table_names"].unique())
    # return df.head()
    yes_flagged_df = df[df["flag"] == "Yes"]
    unique_table_names_series = df["table_names"].drop_duplicates()
    print(f"Tables count {len(unique_table_names_series)}")
    for table_num in range(len(unique_table_names_series)):
        table_name = unique_table_names_series.iloc[table_num]
        table_info_df = df[df["table_names"] == table_name]
        entity: List[str] = list()
        table_name_pascal_case = snake_to_pascal_case(table_name)
        entity.append(f"class {table_name_pascal_case}:")
        entity.append(f"    __table__=\"{table_name}\"")
        print(f"class {table_name_pascal_case}:")
        print(f"    __table__=\"{table_name}\"")
        for item in generate_entity_code(table_info_df):
            print(item)


def snake_to_pascal_case(name: str) -> str:
    return "".join(word.capitalize() for word in name.split("_"))


def generate_entity_code(table_info_df):
    entity: List[str] = list()
    for index, table_row in table_info_df.iterrows():
        column_name: str = table_row["column_names"]
        entity_column: str = ""

        if table_row["data_types"].str.lower() == "number":
            if "primary" in table_row["types"].str.lower():
                entity_column = f"  Column(Integer, primary_key=True, index=True, autoincrement=True)"
            elif "foreign" in table_row["types"].str.lower():
                if "deleted" in table_row["column_names"].str.lower():
                    entity_column = f"  Column(Integer, ForeignKey(\"{table_row["foreign_key_mappings"]}\"), nullable=True)"
                else:
                    entity_column = f"  Column(Integer, ForeignKey(\"{table_row["foreign_key_mappings"]}\"), nullable=False)"
            else:
                entity_column = f"  Column(Integer, nullable=False)"
        elif table_row["data_types"].str.lower() == "str" or table_row["data_types"].str.lower() == "string" or table_row[
            "data_types"].str.lower() == "varchar" or table_row["data_types"].str.lower() == "text":
            if "description" in table_row["column_names"].str.lower() or "comment" in table_row[
                "column_names"].str.lower() or "note" in table_row["column_names"].str.lower():
                entity_column = f"  Column(String(255), nullable=False)"
            else:
                entity_column = f"  Column(String(100), nullable=False)"
        elif table_row["data_types"].str.lower() == "datetime" or table_row["data_types"].str.lower() == "date":
            if "created" in table_row["column_names"].str.lower():
                entity_column = f"  Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))"
            elif "updated" in table_row["column_names"].str.lower() or "modified" in table_row["column_names"].str.lower():
                entity_column = (f" Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), "
                                 f"onupdate=lambda: datetime.now(timezone.utc))")
            else:
                entity_column = f"  Column(DateTime(timezone=True),  nullable=True)"
    return entity
