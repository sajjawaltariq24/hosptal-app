from rest_framework.routers import DefaultRouter
from .views import (DepartmentViewSet,DoctorViewSet,
PatientViewSet,AppionmentViewSet,MedicineViewSet,BillViewSet)

router = DefaultRouter()
router.register('departments', DepartmentViewSet)
router.register('doctors', DoctorViewSet)
router.register('patients', PatientViewSet)
router.register('appiontments', AppionmentViewSet)
router.register('medicines', MedicineViewSet)
router.register('bills', BillViewSet)

urlpatterns = router.urls