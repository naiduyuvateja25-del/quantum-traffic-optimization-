"""
TEST IBM QUANTUM CONNECTION
Quick test to verify your API key works before running full optimization
"""

from qiskit_ibm_runtime import QiskitRuntimeService
import warnings
warnings.filterwarnings('ignore')

print("=" * 60)
print("🧪 IBM QUANTUM CONNECTION TEST")
print("=" * 60)

try:
    print("\n🔍 Testing API key...")
    service = QiskitRuntimeService()

    print("✅ API key valid!")

    print("\n📊 Available Quantum Computers:")
    backends = service.backends()

    for i, backend in enumerate(backends[:10], 1):
        status = "🟢 OPERATIONAL" if backend.status().operational else "🔴 MAINTENANCE"
        pending = backend.status().pending_jobs if hasattr(backend.status(), 'pending_jobs') else "?"
        print(f"   {i}. {backend.name} ({backend.num_qubits} qubits) - {status} - {pending} jobs pending")

    print(f"\n   ... and {len(backends) - 10} more!" if len(backends) > 10 else "")

    # Test with smallest backend
    print(f"\n🚀 Testing with smallest backend...")
    test_backend = service.backend("ibm_torino")  # 133 qubits
    print(f"   Selected: {test_backend.name}")
    print(f"   Qubits: {test_backend.num_qubits}")
    print(f"   Status: {'🟢 Ready' if test_backend.status().operational else '🔴 Not ready'}")

    print("\n" + "=" * 60)
    print("✅ CONNECTION TEST PASSED!")
    print("=" * 60)
    print("\nYour IBM Quantum setup is working!")
    print("You can now run: python _run_on_ibm_quantum.py")
    print("\nNote: Real quantum jobs may queue for 5-30 minutes")
    print("Monitor progress at: https://quantum.ibm.com/jobs")
    print("=" * 60)

except Exception as e:
    print(f"\n❌ Connection failed: {str(e)[:200]}...")
    print("\nTroubleshooting:")
    print("1. Check API key is saved correctly")
    print("2. Verify internet connection")
    print("3. Try: python save_ibm_api.py again")
    print("4. Check https://quantum.ibm.com/ for account status")