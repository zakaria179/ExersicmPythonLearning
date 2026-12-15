unite={'0':'zero',
      '1':'one',
      '2':'two',
      '3':'three',
      '4':'four',
      '5':'five',
      '6':'six',
      '7':'seven',
      '8':'eight',
      '9':'nine'}
dizaneuf = {'0':'ten',
          '1':'eleven',
          '2':'twelve',
          '3':'thirteen',
          '4':'fourteen',
          '5':'fifteen',
          '6':'sixteen',
          '7':'seventeen',
          '8':'eighteen',
          '9':'nineteen'}
dizaine={'1':'ten',
      '2':'twenty',
         '3':'thirty',
         '4':'forty',
         '5':'fifty',
         '6':'sixty',
         '7':'seventy',
         '8':'eighty',
         '9':'ninety'}
def tolatia(num):
      if num=='000':
            return ''
      length = len(num)
      if length==1:
            return unite[num[0]]
      if length==2:
            if num[0]=='1':
                  return dizaneuf[num[1]]
            elif num[1]=='0':
                  return dizaine[num[0]]
            else:
                  return dizaine[num[0]] +'-'+unite[num[1]]
      if length==3:
            if num[0]=='0':
                  if num[1]=='0':
                        return unite[num[2]]
                  else:
                        if num[1]=='1':
                              return dizaneuf[num[2]]
                        elif num[2]=='0':
                              return dizaine[num[1]]
                        else:
                              return dizaine[num[1]] +'-'+unite[num[2]]
                        
                  
            if num[1]=='0' and num[2]=='0':
                  return unite[num[0]]+" hundred"
            elif num[1]=='0':
                  return unite[num[0]]+" hundred " + unite[num[2]]
            elif num[2]=='0':
                  return unite[num[0]]+" hundred " + dizaine[num[1]]
            elif num[1]=='1':
                  return unite[num[0]]+" hundred "+dizaneuf[num[2]]
            else:
                  return unite[num[0]]+" hundred "+dizaine[num[1]]+"-"+unite[num[2]]
def hundrads(num):
      hund = tolatia(num[-3:])
      thous= tolatia(num[:-3])
      if hund and thous:
            return thous + " thousand " + hund
      elif thous : 
            return thous + " thousand"
      return hund

def millones(num):
      thous = hundrads(num[-6:])
      mill=tolatia(num[:-6])
      if mill and thous:
            return mill + " million " + thous 
      elif mill : 
            return mill + " million"
      return thous
def billions(num):
      mill =millones(num[-9:])
      bill=tolatia(num[:-9])
      if bill and mill:
            return bill + " billion " + mill 
      elif bill : 
            return bill + " billion"
      return mill
      
      
                  
def say(number):
      if number < 0 or number >999999999999:
          raise ValueError("input out of range")
      num=str(number)
      length=len(num)
      if length<=3:
            return tolatia(num)
      elif length <= 6:
            return hundrads(num)
      elif length <=9:
            return millones(num)
      elif length <=12:
            return billions(num)