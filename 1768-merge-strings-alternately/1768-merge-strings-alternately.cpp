class Solution {
public:
    string mergeAlternately(string word1, string word2) {
        int l=0,r=0;
        string res="";
        int n1=word1.length();
        int n2=word2.length();
        while(1){
            if(word1[l]=='\0' || word2[r]=='\0'){
                break;
            }
            res=res+word1[l]+word2[r];
            l++;
            r++;
        }
        if((n1-l)!=0){
            res=res+word1.substr(l,n1);
        }
        if((n2-r)!=0){
            res=res+word2.substr(r,n2);
        }
        return res;
    }
};