"""
Tests pour valider le déploiement de l'API Bank Churn
"""
import requests
import json
import time
import sys

BASE_URL = "http://localhost:8000"

# Données de test
VALID_CUSTOMER = {
    "CreditScore": 650,
    "Age": 35,
    "Tenure": 5,
    "Balance": 50000,
    "NumOfProducts": 2,
    "HasCrCard": 1,
    "IsActiveMember": 1,
    "EstimatedSalary": 75000,
    "Geography_Germany": 0,
    "Geography_Spain": 1
}

BATCH_CUSTOMERS = [
    {
        "CreditScore": 650,
        "Age": 35,
        "Tenure": 5,
        "Balance": 50000,
        "NumOfProducts": 2,
        "HasCrCard": 1,
        "IsActiveMember": 1,
        "EstimatedSalary": 75000,
        "Geography_Germany": 0,
        "Geography_Spain": 1
    },
    {
        "CreditScore": 750,
        "Age": 45,
        "Tenure": 8,
        "Balance": 100000,
        "NumOfProducts": 3,
        "HasCrCard": 1,
        "IsActiveMember": 1,
        "EstimatedSalary": 100000,
        "Geography_Germany": 1,
        "Geography_Spain": 0
    }
]

def test_api_availability():
    """Test que l'API est accessible"""
    print("\n🔍 Test 1: Disponibilité de l'API")
    try:
        response = requests.get(f"{BASE_URL}/", timeout=5)
        assert response.status_code == 200
        print("✅ API disponible")
        return True
    except Exception as e:
        print(f"❌ Erreur : {e}")
        return False

def test_root_endpoint():
    """Test l'endpoint racine"""
    print("\n🔍 Test 2: Endpoint racine")
    try:
        response = requests.get(f"{BASE_URL}/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert data["status"] == "running"
        print(f"✅ Réponse : {data}")
        return True
    except Exception as e:
        print(f"❌ Erreur : {e}")
        return False

def test_health_check():
    """Test l'endpoint de santé"""
    print("\n🔍 Test 3: Health check")
    try:
        response = requests.get(f"{BASE_URL}/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["model_loaded"] == True
        print(f"✅ API saine - Modèle chargé : {data['model_loaded']}")
        return True
    except Exception as e:
        print(f"❌ Erreur : {e}")
        return False

def test_docs_endpoint():
    """Test que la doc Swagger est accessible"""
    print("\n🔍 Test 4: Documentation Swagger")
    try:
        response = requests.get(f"{BASE_URL}/docs")
        assert response.status_code == 200
        print("✅ Documentation Swagger accessible")
        return True
    except Exception as e:
        print(f"❌ Erreur : {e}")
        return False

def test_single_prediction():
    """Test une prédiction simple"""
    print("\n🔍 Test 5: Prédiction simple")
    try:
        response = requests.post(f"{BASE_URL}/predict", json=VALID_CUSTOMER)
        assert response.status_code == 200
        data = response.json()
        
        assert "churn_probability" in data
        assert "prediction" in data
        assert "risk_level" in data
        
        assert 0 <= data["churn_probability"] <= 1
        assert data["prediction"] in [0, 1]
        assert data["risk_level"] in ["Low", "Medium", "High"]
        
        print(f"✅ Prédiction réussie :")
        print(f"   - Probabilité de churn : {data['churn_probability']}")
        print(f"   - Prédiction : {'Client part' if data['prediction'] == 1 else 'Client reste'}")
        print(f"   - Risque : {data['risk_level']}")
        return True
    except Exception as e:
        print(f"❌ Erreur : {e}")
        return False

def test_batch_prediction():
    """Test les prédictions en batch"""
    print("\n🔍 Test 6: Prédictions en batch")
    try:
        response = requests.post(f"{BASE_URL}/predict/batch", json=BATCH_CUSTOMERS)
        assert response.status_code == 200
        data = response.json()
        
        assert "predictions" in data
        assert "count" in data
        assert data["count"] == 2
        assert len(data["predictions"]) == 2
        
        for pred in data["predictions"]:
            assert "churn_probability" in pred
            assert "prediction" in pred
        
        print(f"✅ Batch prediction réussie :")
        print(f"   - Nombre de clients traités : {data['count']}")
        for i, pred in enumerate(data["predictions"], 1):
            print(f"   - Client {i} : {pred['churn_probability']} (Risque: {'Part' if pred['prediction'] == 1 else 'Reste'})")
        return True
    except Exception as e:
        print(f"❌ Erreur : {e}")
        return False

def test_invalid_input():
    """Test la gestion des inputs invalides"""
    print("\n🔍 Test 7: Validation des inputs")
    try:
        invalid_data = {
            "CreditScore": 200,  # Trop bas (min 300)
            "Age": 35,
            "Tenure": 5,
            "Balance": 50000,
            "NumOfProducts": 2,
            "HasCrCard": 1,
            "IsActiveMember": 1,
            "EstimatedSalary": 75000,
            "Geography_Germany": 0,
            "Geography_Spain": 1
        }
        response = requests.post(f"{BASE_URL}/predict", json=invalid_data)
        assert response.status_code != 200
        print(f"✅ Validation correcte - Erreur détectée : {response.status_code}")
        return True
    except Exception as e:
        print(f"❌ Erreur : {e}")
        return False

def test_performance():
    """Test la performance des prédictions"""
    print("\n🔍 Test 8: Performance")
    try:
        start_time = time.time()
        
        # Faire 10 prédictions
        for _ in range(10):
            response = requests.post(f"{BASE_URL}/predict", json=VALID_CUSTOMER)
            assert response.status_code == 200
        
        elapsed = time.time() - start_time
        avg_time = elapsed / 10
        
        print(f"✅ Performance acceptable :")
        print(f"   - Temps total : {elapsed:.2f}s pour 10 requêtes")
        print(f"   - Temps moyen : {avg_time*1000:.2f}ms par requête")
        return True
    except Exception as e:
        print(f"❌ Erreur : {e}")
        return False

def main():
    """Lance tous les tests"""
    print("=" * 60)
    print("🧪 Tests de déploiement - Bank Churn Prediction API")
    print("=" * 60)
    print(f"URL de base : {BASE_URL}")
    
    # Vérifier la disponibilité
    max_retries = 5
    for attempt in range(max_retries):
        try:
            requests.get(f"{BASE_URL}/", timeout=2)
            break
        except:
            if attempt < max_retries - 1:
                print(f"⏳ Attente de l'API... ({attempt + 1}/{max_retries})")
                time.sleep(2)
            else:
                print("❌ L'API n'est pas accessible. Assurez-vous qu'elle est lancée.")
                sys.exit(1)
    
    # Lancer les tests
    tests = [
        test_api_availability,
        test_root_endpoint,
        test_health_check,
        test_docs_endpoint,
        test_single_prediction,
        test_batch_prediction,
        test_invalid_input,
        test_performance
    ]
    
    results = []
    for test_func in tests:
        try:
            result = test_func()
            results.append(result)
        except Exception as e:
            print(f"❌ Erreur critique : {e}")
            results.append(False)
    
    # Résumé
    print("\n" + "=" * 60)
    print("📊 RÉSUMÉ DES TESTS")
    print("=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"✅ Réussis : {passed}/{total}")
    print(f"❌ Échoués : {total - passed}/{total}")
    
    if passed == total:
        print("\n🎉 Tous les tests sont passés ! Déploiement OK ✅")
        return 0
    else:
        print("\n⚠️  Certains tests ont échoué. Vérifiez les erreurs ci-dessus.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
