"""
tools.py - Plain-Python tool functions. SINGLE source of truth.
Fungsi tool murni Python. SATU sumber kebenaran.

server.py registers these as MCP tools; the app can also call them directly (fallback).
server.py mendaftarkannya sebagai tool MCP; app juga bisa memanggilnya langsung (fallback).
"""
from __future__ import annotations
from typing import Optional

from mcp_server import tax_rules as tr
from mcp_server.classify_rules import classify_transaction_rules


def list_professions() -> list[dict]:
    """List supported professions and whether their norma is available/verified. / Daftar profesi."""
    return tr.list_professions()


def get_ptkp(status: str) -> dict:
    """PTKP amount for a status such as TK/0 or K/2. / Nilai PTKP untuk suatu status."""
    return {"status": status.upper(), "ptkp": tr.ptkp_for(status), "rules_version": tr.TAX_RULES_VERSION}


def classify_transaction(description: str, amount: int, tx_type: str) -> dict:
    """Rule-based first-pass classification (label, confidence, reason). / Klasifikasi tahap-1."""
    return classify_transaction_rules(description, amount, tx_type).to_dict()


def classify_transactions(transactions: list[dict]) -> list[dict]:
    """Batch rule-based classification. Each item: {description, amount, type}. Same order out.
    Klasifikasi aturan secara batch (satu panggilan untuk semua baris)."""
    return [classify_transaction_rules(t["description"], t["amount"], t["type"]).to_dict() for t in transactions]


def calculate_tax_nppn(gross_income: int, ptkp_status: str, profession_code: str,
                       region_group: str = "provincial_capitals_10", tax_credit: int = 0) -> dict:
    """Deterministic NPPN tax estimate in Rupiah. / Estimasi pajak NPPN deterministik."""
    return tr.calculate_nppn_tax(gross_income, ptkp_status, profession_code, region_group,
                                 tax_credit=tax_credit).to_dict()


def calculate_tax_bookkeeping(gross_income: int, deductible_expenses: int, ptkp_status: str,
                              tax_credit: int = 0) -> dict:
    """Deterministic bookkeeping-mode tax estimate. / Estimasi pajak mode pembukuan."""
    return tr.calculate_bookkeeping_tax(gross_income, deductible_expenses, ptkp_status, tax_credit).to_dict()


def compare_tax_modes(gross_income: int, deductible_expenses: int, ptkp_status: str,
                      profession_code: str, region_group: str = "provincial_capitals_10",
                      tax_credit: int = 0, norm_rate_override: Optional[float] = None) -> dict:
    """Compare NPPN vs bookkeeping and recommend one. norm_rate_override is for demos only.
    Bandingkan NPPN vs pembukuan. norm_rate_override hanya untuk demo."""
    return tr.compare_modes(gross_income, deductible_expenses, ptkp_status, profession_code,
                            region_group, norm_rate=norm_rate_override, tax_credit=tax_credit)


TOOLS = {f.__name__: f for f in (list_professions, get_ptkp, classify_transaction, classify_transactions,
                                 calculate_tax_nppn, calculate_tax_bookkeeping, compare_tax_modes)}
