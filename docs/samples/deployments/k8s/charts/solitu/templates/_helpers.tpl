{{/* vim: set filetype=mustache */}}
{{/*
Expand the name of the chart.
*/}}
{{- define "solitu.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{/*
Create a default fully qualified app name.
We truncate at 63 chars because some Kubernetes name fields are limited to this (by the DNS naming spec).
*/}}
{{- define "solitu.fullname" -}}
{{- $name := default .Chart.Name .Values.nameOverride -}}
{{- printf "%s-%s" .Release.Name $name | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "solitu.analyzer.fullname" -}}
{{ include "solitu.fullname" . | printf "%s-analyzer" }}
{{- end -}}
{{- define "solitu.anonymizer.fullname" -}}
{{ include "solitu.fullname" . | printf "%s-anonymizer" }}
{{- end -}}
{{- define "solitu.anonymizerimage.fullname" -}}
{{ include "solitu.fullname" . | printf "%s-image-redactor" }}
{{- end -}}

{{- define "solitu.analyzer.address" -}}
{{template "solitu.analyzer.fullname" .}}:{{.Values.analyzer.service.externalPort}}
{{- end -}}

{{- define "solitu.anonymizer.address" -}}
{{template "solitu.anonymizer.fullname" .}}:{{.Values.anonymizer.service.externalPort}}
{{- end -}}

{{- define "solitu.anonymizerimage.address" -}}
{{template "solitu.anonymizerimage.fullname" .}}:{{.Values.anonymizerimage.service.externalPort}}
{{- end -}}

{{- define "solitu.rbac.version" }}rbac.authorization.k8s.io/v1{{ end -}}