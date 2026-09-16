from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.interview import (
    InterviewAnswer,
    InterviewQuestion,
    InterviewReport,
    InterviewSession,
)
from app.schemas.interview import (
    InterviewAnswerCreate,
    InterviewAnswerUpdate,
    InterviewQuestionCreate,
    InterviewQuestionUpdate,
    InterviewReportCreate,
    InterviewReportUpdate,
    InterviewSessionCreate,
    InterviewSessionUpdate,
)


class CRUDInterviewSession(
    CRUDBase[InterviewSession, InterviewSessionCreate, InterviewSessionUpdate]
):
    def create_for_profile(
        self,
        db: Session,
        obj_in: InterviewSessionCreate,
        profile_id: UUID,
        title: str,
    ) -> InterviewSession:
        db_obj = self.model(
            profile_id=profile_id,
            title=title,
            job_offer_id=obj_in.job_offer_id,
            status=obj_in.status,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_profile_id(
        self,
        db: Session,
        profile_id: UUID,
    ) -> list[InterviewSession]:
        return list(
            db.scalars(
                select(InterviewSession)
                .where(InterviewSession.profile_id == profile_id)
                .order_by(InterviewSession.created_at.desc())
            ).all()
        )


class CRUDInterviewQuestion(
    CRUDBase[
        InterviewQuestion,
        InterviewQuestionCreate,
        InterviewQuestionUpdate,
    ]
):
    def create_for_session(
        self,
        db: Session,
        obj_in: InterviewQuestionCreate,
        session_id: UUID,
    ) -> InterviewQuestion:
        db_obj = self.model(
            interview_session_id=session_id,
            question=obj_in.question,
            question_order=obj_in.order_index,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_session_id(
        self,
        db: Session,
        session_id: UUID,
    ) -> list[InterviewQuestion]:
        return list(
            db.scalars(
                select(InterviewQuestion)
                .where(InterviewQuestion.interview_session_id == session_id)
                .order_by(InterviewQuestion.question_order)
            ).all()
        )


class CRUDInterviewAnswer(
    CRUDBase[InterviewAnswer, InterviewAnswerCreate, InterviewAnswerUpdate]
):
    def create_for_question(
        self,
        db: Session,
        obj_in: InterviewAnswerCreate,
    ) -> InterviewAnswer:
        db_obj = self.model(
            interview_question_id=obj_in.question_id,
            answer=obj_in.answer,
            ai_score=obj_in.score,
            ai_feedback=obj_in.feedback,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_question_id(
        self,
        db: Session,
        question_id: UUID,
    ) -> InterviewAnswer | None:
        return db.scalar(
            select(InterviewAnswer).where(
                InterviewAnswer.interview_question_id == question_id
            )
        )


class CRUDInterviewReport(
    CRUDBase[InterviewReport, InterviewReportCreate, InterviewReportUpdate]
):
    def create_for_session(
        self,
        db: Session,
        obj_in: InterviewReportCreate,
        session_id: UUID,
    ) -> InterviewReport:
        db_obj = self.model(
            interview_session_id=session_id,
            overall_score=obj_in.final_score or 0,
            strengths=obj_in.strengths,
            weaknesses=obj_in.weaknesses,
            recommendations=obj_in.recommendations,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_session_id(
        self,
        db: Session,
        session_id: UUID,
    ) -> InterviewReport | None:
        return db.scalar(
            select(InterviewReport).where(
                InterviewReport.interview_session_id == session_id
            )
        )


interview_session = CRUDInterviewSession(InterviewSession)
interview_question = CRUDInterviewQuestion(InterviewQuestion)
interview_answer = CRUDInterviewAnswer(InterviewAnswer)
interview_report = CRUDInterviewReport(InterviewReport)
