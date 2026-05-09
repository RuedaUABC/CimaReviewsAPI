from typing import List, Optional, Dict, Any
from app.repositories.report_repository import ReportRepository
from app.schemas.report import ReportCreate, ReportUpdate

class ReportService:
    def __init__(self):
        self.repository = ReportRepository()

    def list_reports(self, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        return self.repository.get_all(skip, limit)

    def get_report(self, report_id: str) -> Optional[Dict[str, Any]]:
        return self.repository.get_by_id(report_id)

    def create_report(self, data: ReportCreate) -> Dict[str, Any]:
        return self.repository.create(data.model_dump())

    def update_report(self, report_id: str, data: ReportUpdate) -> Optional[Dict[str, Any]]:
        return self.repository.update(report_id, data.model_dump(exclude_unset=True))
