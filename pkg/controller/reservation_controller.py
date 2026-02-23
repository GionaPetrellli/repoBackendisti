from fastapi import APIRouter, Depends, status
from pkg.config.mogodb import get_mongoDb
from pkg.dto.reservation_dto import InsertReservation, ReservationDto
from pkg.repository.book_repo import BookRepository
from pkg.repository.reservation_repo import ReservationRepository
from pkg.service.reservation_service import ReservationService


router = APIRouter(prefix='/api/internal/reservations',tags=['Reservations'])


mongo_db = get_mongoDb()
def get_reservation_service() -> ReservationService:
    return ReservationService(ReservationRepository(mongo_db), BookRepository(mongo_db))


@router.post('/v1', response_model=ReservationDto, status_code=status.HTTP_201_CREATED)
def create_reservation(reservation: InsertReservation, service: ReservationService = Depends(get_reservation_service)):
    return service.create_reservation(reservation)


@router.get('/{id}/v1', response_model=ReservationDto)
def get_reservation_by_id(id: str, service: ReservationService = Depends(get_reservation_service)):
    return service.get_reservation_by_Id(id)


@router.patch('/{reservation_id}/v1')
def update_reservation(reservation_id: str, service: ReservationService = Depends(get_reservation_service)):
    return service.update_reservation(reservation_id)


@router.delete('/{id}/v1')
def delete_reservation(id: str, service: ReservationService = Depends(get_reservation_service)):
    return service.delete_reservation_by_id(id)