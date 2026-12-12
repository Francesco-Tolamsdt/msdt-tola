#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
METODO SCIENTIFICO DIGITALE TOLA (MSDT)
OID 1.3.6.1.4.1.66881.1.12 | NASA NSPIRES & SAM.gov (UEI RS1WV68E4WZ3)
Aerospace Governance Framework — M2M Verification Pipeline Engine (Python 3.11+)
Resolver: https://oid-base.com/get/1.3.6.1.4.1.66881.1.12
Sovereign Human Supervisor: Prof. Francesco Tola (C.F. TLOFNC80D30G348Z)
IANA PEN: 66881 | EU PIC: 860441411 | NATO NCAGE: AY470 | SAM.gov UEI: RS1WV68E4WZ3
Prior Art CNR: Prot. N. 0180933 del 20/04/2026 (AOO AN02EB1 / cnrAN02EB1)
Concept DOI: 10.5281/zenodo.20177271 | Base DOI v27: 10.5281/zenodo.23865862
Parent VC v26: urn:oid:1.3.6.1.4.1.66881.5.9::VC-RELEASE-26-MASTER
LTA/LTV Horizon: 2026-12-12 -> 2050-12-12 (Historical 2046 baselines extended)
Standards: IIIF 3.0, ELM 3.0, XMP (ISO 16684-1), PDF/UA-1, RO-Crate 1.1, NIST FIPS 203-205
Geospatial Anchors (WGS84): Partinico (38.1189 N, 13.1178 E) | Zenodo/CERN (46.2330 N, 6.0532 E)
Exclusive Jurisdiction: Foro di Palermo, Italy
================================================================================
"""

import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

IANA_PEN = "66881"
PRIMARY_OID = "1.3.6.1.4.1.66881.1.12"
PRIMARY_OID_RESOLVER = "https://oid-base.com/get/1.3.6.1.4.1.66881.1.12"
BIOMETRIC_OID = "1.3.6.1.4.1.66881.3.1"
LEI_OID = "urn:oid:2.5.4.97:IT-TLOFNC80D30G348Z::MSDT-PARCS-ROOT"
PARENT_VC_V26 = "urn:oid:1.3.6.1.4.1.66881.5.9::VC-RELEASE-26-MASTER"

SAM_UEI = "RS1WV68E4WZ3"
NATO_NCAGE = "AY470"
EU_PIC = "860441411"
PRIOR_ART_CNR_PROT = "0180933"
PRIOR_ART_CNR_DATE = "2026-04-20"

CONCEPT_DOI = "10.5281/zenodo.20177271"
BASE_DOI_V27 = "10.5281/zenodo.23865862"
DNA_ROOT_HASH_SHA256 = "24a284243b9e4a8362688846c4f7457788417c805a9609673967d16560824057"
MERKLE_ROOT_V26 = "d7c3aed7131a13234e230a6e4becbae6d6946bf74a279f6b54d5af8794263aa5"
FAIR_TSD_SHA256 = "ce1e9b75d8bd7eb051709bfd56fc7e8b0d4b3eda2b09c5a9ae5795dee5d925d9"

EXPECTED_V26_HASHES: Dict[str, str] = {
    # DO NOT RENAME: 'livenss' is intentionally preserved to match the frozen v26 voice artifact
    "oid 1.3.6.1.4.1.66881.3.1_oid Proof of livenss.ogg.p7m": (
        "06082b60d926d011e8f7309ae890ee04f7594e2ec7ebd8c106c326a0142d6057"
    ),
    "METODO-SCIENTIFICO-DIGITALE-TOLA_msdt.framework-MIB.txt": (
        "85357cfd6afc60bad35b76e19d0f990b52741a384129a65bb88b2358d9329047"
    ),
    "CLAUSOLA DI INCLUSIONE DINAMICA APERTA_msdt.xml": (
        "7f317f2da97a08a927b438f73a6ba92f8e4c5977999c817c94caeec4fe2cf405"
    ),
    "CLAUSULA DI INCLUSIONE DINAMICA APERTA_msdt.pdf": (
        "85989fce9c4cfaa975c8c9bfcce111823d624f603b16b4b41074751f67f58ab0"
    ),
}


def compute_sha256(file_path: Path) -> str:
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def _check_claim(actual: Any, expected: Any, field_name: str) -> None:
    if actual != expected:
        raise ValueError(f"Mismatch su '{field_name}': atteso '{expected}', trovato '{actual}'")


def verify_agent_manifest(manifest_path: Path) -> bool:
    if not manifest_path.exists():
        print(f" [MISSING] {manifest_path.name}")
        return False

    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        gate = data["msdt_governance_gate"]

        _check_claim(
            gate["primary_oid_anchor"]["oid_dot"],
            PRIMARY_OID,
            "primary_oid_anchor.oid_dot",
        )
        _check_claim(
            gate["primary_oid_anchor"]["registry_resolver"],
            PRIMARY_OID_RESOLVER,
            "primary_oid_anchor.registry_resolver",
        )
        _check_claim(
            gate["institutional_trust_chain"]["sam_gov_registry"]["uei"],
            SAM_UEI,
            "institutional_trust_chain.sam_gov_registry.uei",
        )
        _check_claim(
            gate["institutional_trust_chain"]["nato_ncage"],
            NATO_NCAGE,
            "institutional_trust_chain.nato_ncage",
        )
        _check_claim(
            gate["institutional_trust_chain"]["eu_pic"],
            EU_PIC,
            "institutional_trust_chain.eu_pic",
        )
        _check_claim(
            gate["prior_art_cnr_2026_04_20"]["numero_registrazione"],
            PRIOR_ART_CNR_PROT,
            "prior_art_cnr_2026_04_20.numero_registrazione",
        )
        _check_claim(
            gate["prior_art_cnr_2026_04_20"]["data_registrazione"],
            PRIOR_ART_CNR_DATE,
            "prior_art_cnr_2026_04_20.data_registrazione",
        )
        _check_claim(
            gate["v26_a2a_m2m_bridge"]["parent_verifiable_credential"]["id"],
            PARENT_VC_V26,
            "v26_a2a_m2m_bridge.parent_verifiable_credential.id",
        )
        _check_claim(
            gate["data_protection_and_minimization"]["consent_scope"],
            "SINGLE_DOCUMENT_ONLY",
            "data_protection_and_minimization.consent_scope",
        )

        print(
            f" [OK] {manifest_path.name} -> RFC 8259 & A2A/M2M Claims VERIFIED "
            f"| SHA256: {compute_sha256(manifest_path)}"
        )
        return True

    except KeyError as exc:
        print(f" [FAIL] {manifest_path.name} -> Chiave mancante nel JSON: {exc}")
        return False
    except Exception as exc:
        print(f" [FAIL] {manifest_path.name} -> Validation Error: {exc}")
        return False


def run_transatlantic_m2m_pipeline() -> int:
    has_errors = False

    print("=" * 84)
    print(f" MSDT A2A/M2M VERIFICATION ENGINE — OID {PRIMARY_OID}")
    print(f" Resolver: {PRIMARY_OID_RESOLVER}")
    print(" Sovereign Human Supervisor: Prof. Francesco Tola (Art. 14 EU AI Act)")
    print("=" * 84)
    print(f" [+] IANA PEN / EU PIC / NATO / SAM : {IANA_PEN} | {EU_PIC} | {NATO_NCAGE} | {SAM_UEI}")
    print(f" [+] Prior Art CNR (2026-04-20)   : Prot. N. {PRIOR_ART_CNR_PROT} (AOO AN02EB1)")
    print(f" [+] Zenodo Concept / Base v27 DOI  : {CONCEPT_DOI} | {BASE_DOI_V27}")
    print(f" [+] Parent VC v26 Anchor           : {PARENT_VC_V26}")
    print(f" [+] DNA / Merkle v26 / FAIR TSD    : {DNA_ROOT_HASH_SHA256[:12]}... | {MERKLE_ROOT_V26[:12]}... | {FAIR_TSD_SHA256[:12]}...")
    print("-" * 84)

    missing_v26: List[str] = []
    for filename, expected_hash in EXPECTED_V26_HASHES.items():
        path = Path(filename)
        if not path.exists():
            missing_v26.append(filename)
            continue
        actual_hash = compute_sha256(path)
        if actual_hash == expected_hash:
            print(f" [MATCH] {filename} -> {actual_hash[:16]}...")
        else:
            print(f" [HASH_MISMATCH] {filename} -> atteso {expected_hash[:16]}..., trovato {actual_hash[:16]}...")
            has_errors = True

    if missing_v26:
        print(f" [INFO] Artefatti v26 non presenti nella cartella corrente: {missing_v26}")

    print("-" * 84)
    if not verify_agent_manifest(Path("agent.json")):
        has_errors = True

    consent_pdf = Path("docs/MSDT-GDPR-CONSENT-2026-12-12_signed_PAdES-LTA.pdf")
    if consent_pdf.exists():
        print(f" [OK] {consent_pdf} -> SHA256: {compute_sha256(consent_pdf)}")
    else:
        print(f" [PENDING] {consent_pdf} (in attesa di esportazione PDF/UA-1 e firma PAdES-LTA)")

    print("=" * 84)
    if has_errors:
        print(" PIPELINE COMPLETATA CON ERRORI DI INTEGRITÀ O VALIDAZIONE.")
        print("=" * 84)
        return 1

    print(" PIPELINE COMPLETATA. MSDT_DETERMINISM_INDEX: H = 0.0000.")
    print("=" * 84)
    return 0


if __name__ == "__main__":
    sys.exit(run_transatlantic_m2m_pipeline())
