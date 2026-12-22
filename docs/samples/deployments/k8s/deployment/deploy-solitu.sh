#!/bin/bash
REGISTRY=${1:-ghcr.io/hassanhamza}
TAG=${2:-latest}
RELEASE=${3:-demo}
helm install $RELEASE --set registry=$REGISTRY,tag=$TAG ../charts/solitu --namespace solitu