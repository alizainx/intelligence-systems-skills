use strict; use warnings;
my $s = "k1=v1;k2=v2";
my %h = $s =~ /(\w+)=(\w+)/g;
die "bad" unless $h{k1} eq 'v1' && $h{k2} eq 'v2';
my $evil = "a.b";
die "metachar leaked" if "aXb" =~ /^\Q$evil\E$/;
print "OK\n";
