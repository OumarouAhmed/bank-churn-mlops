# ✅ GUIDE DE VÉRIFICATION DU DÉPLOIEMENT

## 🎯 OBJECTIF
Vérifier que votre déploiement MLOps est correct et fonctionnel.

---

## 📋 ÉTAPES DE VÉRIFICATION (À SUIVRE DANS L'ORDRE)

### ✅ ÉTAPE 1: Vérifier le conteneur Docker local
**Objectif:** S'assurer que le conteneur est actif

```powershell
# Vérifier les conteneurs en cours
docker ps | findstr bank-churn
```

**Résultat attendu:**
```
bank-churn-api-test   Up 30 minutes   0.0.0.0:8000->8000/tcp
```

✅ **Status:** Si vous voyez "Up", c'est bon !  
❌ **Erreur:** Si rien n'apparaît, relancer le conteneur

---

### ✅ ÉTAPE 2: Tester la connexion locale
**Objectif:** Vérifier que l'API répond sur localhost

```powershell
curl http://localhost:8000/
```

**Résultat attendu:**
```json
{
  "message": "Bank Churn Prediction API",
  "version": "1.0.0",
  "status": "running",
  "docs": "/docs"
}
```

✅ **Status:** Si vous recevez une réponse JSON, c'est bon !  
❌ **Erreur:** L'API n'est pas accessible localement

---

### ✅ ÉTAPE 3: Vérifier la santé du modèle
**Objectif:** Vérifier que le modèle ML est chargé

```powershell
curl http://localhost:8000/health
```

**Résultat attendu:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

✅ **Status:** Si `model_loaded` = `true`, c'est bon !  
❌ **Erreur:** Le modèle n'a pas pu être chargé

---

### ✅ ÉTAPE 4: Tester une prédiction locale
**Objectif:** Vérifier que le modèle fait des prédictions

**Copier-coller ce code dans PowerShell :**

```powershell
$url = "http://localhost:8000/predict"
$body = @{
    CreditScore = 700
    Age = 40
    Tenure = 7
    Balance = 80000
    NumOfProducts = 3
    HasCrCard = 1
    IsActiveMember = 0
    EstimatedSalary = 90000
    Geography_Germany = 1
    Geography_Spain = 0
} | ConvertTo-Json

$response = Invoke-WebRequest -Uri $url -Method Post -ContentType "application/json" -Body $body
$response.Content | ConvertFrom-Json | ConvertTo-Json
```

**Résultat attendu:**
```json
{
  "churn_probability": 0.2828,
  "prediction": 0,
  "risk_level": "Low"
}
```

✅ **Status:** Si vous avez une prédiction, c'est bon !  
❌ **Erreur:** Le modèle ne peut pas prédire

---

### ✅ ÉTAPE 5: Accéder à la documentation Swagger
**Objectif:** Vérifier que la documentation est accessible

**Dans le navigateur:**
```
http://localhost:8000/docs
```

✅ **Status:** Vous voyez l'interface Swagger avec les endpoints ?  
❌ **Erreur:** La doc n'est pas accessible

---

### ✅ ÉTAPE 6: Tester Azure (Déploiement cloud)
**Objectif:** Vérifier que l'API fonctionne sur Azure

```powershell
# Test health
curl "https://bank-churn.jollytree-e2984652.francecentral.azurecontainerapps.io/health"
```

**Résultat attendu:**
```json
{"status":"healthy","model_loaded":true}
```

✅ **Status:** Si vous recevez la réponse, Azure fonctionne !  
❌ **Erreur:** L'API Azure n'est pas accessible

---

### ✅ ÉTAPE 7: Tester une prédiction Azure
**Objectif:** Vérifier que l'API cloud prédit correctement

**Copier-coller ce code dans PowerShell :**

```powershell
$url = "https://bank-churn.jollytree-e2984652.francecentral.azurecontainerapps.io/predict"
$body = @{
    CreditScore = 700
    Age = 40
    Tenure = 7
    Balance = 80000
    NumOfProducts = 3
    HasCrCard = 1
    IsActiveMember = 0
    EstimatedSalary = 90000
    Geography_Germany = 1
    Geography_Spain = 0
} | ConvertTo-Json

$response = Invoke-WebRequest -Uri $url -Method Post -ContentType "application/json" -Body $body
$response.Content | ConvertFrom-Json | ConvertTo-Json
```

**Résultat attendu:**
```json
{
  "churn_probability": 0.2828,
  "prediction": 0,
  "risk_level": "Low"
}
```

✅ **Status:** Si les résultats sont identiques à localhost, c'est bon !  
❌ **Erreur:** Azure a un problème

---

### ✅ ÉTAPE 8: Vérifier les logs Docker
**Objectif:** Vérifier qu'il n'y a pas d'erreurs

```powershell
docker logs bank-churn-api-test
```

**À rechercher:**
- ✅ "Application startup complete" (bon)
- ✅ "Modele charge avec succes" (bon)
- ❌ "ERROR" (mauvais)
- ❌ "Exception" (mauvais)

---

### ✅ ÉTAPE 9: Exécuter les tests automatisés
**Objectif:** Valider tous les endpoints

```powershell
cd c:\Users\pc\Desktop\bank-churn-mlops
python test_deployment.py
```

**Résultat attendu:**
```
✅ Réussis : 8/8
❌ Échoués : 0/8

🎉 Tous les tests sont passés ! Déploiement OK ✅
```

---

### ✅ ÉTAPE 10: Vérifier Azure Container Apps
**Objectif:** S'assurer que le conteneur Azure est actif

```powershell
az containerapp show --name bank-churn --resource-group rg-mlops-bank-churn --query properties.runningStatus
```

**Résultat attendu:**
```
"Running"
```

✅ **Status:** Si c'est "Running", tout est bon !

---

## 📊 CHECKLIST FINALE

Cochez toutes les cases ✅ :

- [ ] Conteneur Docker actif (`docker ps`)
- [ ] API locale répond (`http://localhost:8000/`)
- [ ] Health check local OK (`/health`)
- [ ] Prédiction locale fonctionne (`/predict`)
- [ ] Swagger accessible (`/docs`)
- [ ] Azure health check OK
- [ ] Prédiction Azure fonctionne
- [ ] Logs Docker sans erreurs
- [ ] Tests automatisés passent (8/8)
- [ ] Container Apps Azure en Running

---

## 🎓 RÉSUMÉ POUR LE PROF

**Dire au professeur :**

> "J'ai déployé une API de prédiction de churn sur Azure Container Apps. 
> - J'ai testé localement sur localhost:8000 ✅
> - J'ai déployé sur Azure ✅  
> - 8/8 tests automatisés passent ✅
> - L'API prédit correctement les clients à risque de churn ✅
> - Tout est documenté avec Swagger ✅"

---

## 🚀 COMMANDES RAPIDES

```powershell
# Tout vérifier en une fois
Write-Host "=== Test 1: Conteneur ===" ; docker ps | findstr bank-churn
Write-Host "`n=== Test 2: Local Health ===" ; curl http://localhost:8000/health
Write-Host "`n=== Test 3: Azure Health ===" ; curl https://bank-churn.jollytree-e2984652.francecentral.azurecontainerapps.io/health
Write-Host "`n=== Test 4: Tests Auto ===" ; python test_deployment.py
```

---

## ❓ SI VOUS AVEZ DES ERREURS

| Erreur | Cause | Solution |
|--------|-------|----------|
| Conteneur pas actif | API pas lancée | `docker run -p 8000:8000 bank-churn-api:latest` |
| localhost ne répond pas | Mauvais port | Vérifier `docker ps` |
| Prédiction échoue | Modèle pas chargé | Vérifier `model/churn_model.pkl` existe |
| Azure ne répond pas | Conteneur pas démarré | Vérifier dans le portail Azure |
| Tests échouent | Endpoints manquants | Vérifier `app/main.py` |

---

## 📞 CONTACT & SUPPORT

**Logs locale:**
```powershell
docker logs bank-churn-api-test
```

**Logs Azure:**
```powershell
az containerapp logs show --name bank-churn --resource-group rg-mlops-bank-churn
```

**Redémarrer le conteneur:**
```powershell
docker restart bank-churn-api-test
```

---

---

## 6.8.13 Vérification finale
Comparez avec le script Bash :

| Élément | Script Bash | Graphique d'interface |
|--------|-------------|-----------------------|
| Groupe de ressources | rg-MLopsyy (France centrale) | ✅ Identique |
| ACR | Nom unique avec horodatage | ✅ Identique (5-50 caractères alphanumériques) |
| Emplacement de repli | L'Europe de l'Ouest est bloquée | ✅ Géré manuellement |
| Analyse des journaux | Créé avec nom aléatoire | ✅ Identique |
| Environnement | env-mlops-workshop | ✅ Identique |
| Application conteneur | bank-churn-api port 8000 | ✅ Identique (2-32 caractères) |
| Image | bank-churn-api:v1 | ✅ Identique |
| Entrée | Externe, HTTP, port 8000 | ✅ Identique |
| Répliques | min=1, max=1 | ✅ Identique |

## 6.8.14 Points d'Attention
- **Timestamp dans ACR :** Dans le portail, générerez-le manuellement (ex: `date +%s` dans Cloud Shell).
- **Authentification ACR :** Pour les scénarios de production, envisagez d'utiliser une identité gérée au lieu des identifiants administrateur pour une sécurité et une gestion améliorée.
- **Variables d'environnement :** Si votre application en a besoin, ajoutez-les dans l'onglet « Paramètres » du Container App.
- **Logs :** Les logs sont automatiquement envoyés à Log Analytics configuré dans l'environnement.
- **Sécurité réseau :** Pour restreindre l'accès, vous pouvez configurer ultérieurement des restrictions d'adresse IP sur l'entrée de votre application conteneur.

## 6.8.15 Résumé des URL
- **Portail Azure :** https://portal.azure.com
- **Votre API :** https://bank-churn-api.[...].azurecontainerapps.io
- **Bilan de santé :** /health
- **Documentation :** /docs (Swagger)
- **ACR :** acrmlopsjean1648826400.azurecr.io
- **Durée totale :** ≈15-20 minutes via l'interface graphique
- **Coût estimé :** ~5-10€/mois (ACR Basic + Container App en fonctionnement)

Remarque : Il est important de conserver la section existante « Surveillance des Coûts {#sec-module4-couts} » qui convient immédiatement cette partie dans votre fichier.

**✅ Vous êtes prêt !** 🚀
