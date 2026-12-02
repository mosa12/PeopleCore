from decimal import Decimal
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.payroll import PayrollInput, calculate
client=TestClient(app)
def test_payroll_decimal_calculation():
    result=calculate(PayrollInput(employee_id="PC-1",basic=Decimal("50000"),hra=Decimal("10000"),allowances=Decimal("5000"),pf_rate=Decimal("0.12")))
    assert result["gross"]==Decimal("65000.00")
    assert result["pf"]==Decimal("6000.00")
    assert result["net_pay"]==Decimal("59000.00")
def test_negative_basic_rejected():
    with pytest.raises(Exception): PayrollInput(employee_id="PC-1",basic=-1)
def test_payroll_endpoint():
    response=client.post("/payroll/calculate",json={"employee_id":"PC-1","basic":"50000","hra":"10000"})
    assert response.status_code==200 and response.json()["currency"]=="INR"
def test_analytics():
    response=client.post("/analytics/workforce",json={"employees":[{"department":"Engineering"}],"attendance":[{"status":"Present"}]})
    assert response.json()["headcount"]==1
