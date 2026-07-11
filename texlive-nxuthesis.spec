%global tl_name nxuthesis
%global tl_revision 78731

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.1.0
Release:	%{tl_revision}.1
Summary:	Thesis template for Ningxia University
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/unicodetex/latex/nxuthesis
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nxuthesis.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nxuthesis.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a LaTeX thesis template for Ningxia University in
order to make it easy to write theses for graduate students.

