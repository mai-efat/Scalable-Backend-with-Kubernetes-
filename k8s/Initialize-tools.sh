kubectl exec -n posts-app mongodb-0 -- mongosh --eval 'rs.initiate({_id: "rs0", members: [{_id: 0, host: "mongodb-0.mongodb-headless.posts-app.svc.cluster.local:27017"}, {_id: 1, host: "mongodb-1.mongodb-headless.posts-app.svc.cluster.local:27017"}, {_id: 2, host: "mongodb-2.mongodb-headless.posts-app.svc.cluster.local:27017"}]})'


kubectl apply -f https://raw.githubusercontent.com/kubernetes/ingress-nginx/controller-v1.8.2/deploy/static/provider/aws/deploy.yaml

kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
kubectl patch deployment metrics-server -n kube-system --type='json' -p='[{"op": "add", "path": "/spec/template/spec/containers/0/args/-", "value": "--kubelet-insecure-tls"}]'