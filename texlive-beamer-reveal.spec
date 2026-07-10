%global tl_name beamer-reveal
%global tl_revision 78638

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.10
Release:	%{tl_revision}.1
Summary:	Convert beamer slides to reveal.js HTML presentations
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/beamer-contrib/beamer-reveal
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/beamer-reveal.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/beamer-reveal.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/beamer-reveal.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Beamer is a very powerful and convenient document class to create
presentations and slides. However, integrating multimedia in it, is
still a bit of a faff. The (limited) functionality heavily relies on the
availability of acroread. This package allows you to convert your beamer
presentation to the reveal.js framework, rendering your presentation as
an HTML website in your browser. This allows for easy incorporation of
videos, audio fragments, iframe chunks, images and LaTeX animations.

