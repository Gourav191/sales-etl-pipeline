from dataclasses import dataclass,field

@dataclass
class ETLReport:
    records_read: int=0
    duplicates_removed: int=0
    missing_values: dict=field(default_factory=dict)
    invalid_dates: int=0
    records_after_cleaning: int=0
    records_inserted: int=0
    status: str="Not Started"
    error_message: str=""

    def display(self):
        print(
            f"\n========== ETL REPORT =========="
            f"\nRecords read           : {self.records_read}"
            f"\nDuplicate Removed      : {self.duplicates_removed}"
            f"\nMissing Values         : {self.missing_values}"
            f"\nInvalid Dates          : {self.invalid_dates}"
            f"\nRecords After Cleaning : {self.records_after_cleaning}"
            f"\nRecords Inserted       : {self.records_inserted}"
            f"\nStatus of ETL          : {self.status}"
            f"\nError                  : {self.error_message}"
            f"\n================================"
            )
